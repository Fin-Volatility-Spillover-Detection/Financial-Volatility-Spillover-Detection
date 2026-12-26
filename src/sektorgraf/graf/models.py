"""Grafı VERİDEN ÖĞRENEN graf modelleri (hazır graf kullanılmaz; docs/literatur_graf.md §3).

Hepsi LSTM modelleriyle aynı arayüzde: forward(x [B, L, N]) → ŷ [B, N] (ölçeklenmiş log RV, bir sonraki dönem).
native_influence(X) → öğrenilen ağ W [N, N], W[i, j] = j → i (satır etkilenen, sütun etkileyen), köşegen 0.

Kaynaklar (lisanslar: THIRD_PARTY_NOTICES.md). Resmi kodlardan uyarlanan kısımlar işaretli; değişiklikler:
tek adımlı tahmin (ufuk 1, girdi boyutu 1), cihaz sabitleri kaldırıldı, hazır graf girdileri kapalı,
değerlendirmede (eval) rastgelelik yok (GIRF ve tohum kararlılığı için gerekli), kanal sayıları küçültüldü (49 düğüm).

  gnnhar   G1  GNNHAR (Zhang vd. 2025) uyarlaması: HAR + öğrenilen yönlü graf üzerinde 1 GNN katmanı   [kendi kodumuz]
  agcrn    G2  AGCRN (Bai vd. 2020), yönlü düğüm gömmesi sürümü                                         [resmi kod, MIT]
  gwnet        Graph WaveNet (Wu vd. 2019), yalnızca öğrenilen matris                                   [resmi kod, MIT]
  mtgnn    G3  MTGNN (Wu vd. 2020), graf öğrenme katmanı                                               [resmi kod, MIT]
  stemgnn      StemGNN (Cao vd. 2020), yeniden yazıldı (depoda lisans dosyası yok)                     [kendi kodumuz]
  gts      G4  GTS (Shang vd. 2021), kNN önsel graf cezası KAPALI                                       [resmi kod, Apache-2.0]
  gatgru   G5  GAT + GRU, tam bağlantılı grafta dikkat (önce uzay, sonra zaman)                         [kendi kodumuz]
  tgat         Temporal GAT (önce zaman: GRU, sonra uzay: GAT)                                          [kendi kodumuz]
  nri          NRI (Kipf vd. 2018): MLP kodlayıcı + RNN kod çözücü                                      [resmi kod, MIT]
  dnri         dNRI (Graber & Schwing 2020) sadeleştirilmiş: zamanla değişen graf, yalnızca önsel (ileri) ağ  [kendi]
  cuts         CUTS+ (Cheng vd. 2024) çekirdeği: öğrenilen nedensel matris + MPNN-GRU, tek aşamalı eğitim  [resmi kod, MIT]
"""

import math

import numpy as np
import torch
import torch.nn.functional as F
from torch import nn

from sektorgraf.dl.models.base import SectorModel

# GTS'in düğüm özellikleri (eğitim dönemi serileri) için sağlayıcı: betik tarafından ayarlanır.
# NODE_FEATS_PROVIDER(source: str) -> np.ndarray [T_train, N] (ölçeklenmiş)
NODE_FEATS_PROVIDER = None


def _offdiag_zero(M: np.ndarray) -> np.ndarray:
    M = np.array(M, dtype=float)
    np.fill_diagonal(M, 0.0)
    return M


def _xavier_init(module: nn.Module):
    for p in module.parameters():
        if p.dim() > 1:
            nn.init.xavier_uniform_(p)


def _gumbel_softmax(logits, tau=0.5, hard=False):
    return F.gumbel_softmax(logits, tau=tau, hard=hard, dim=-1)


# =====================================================================================================
# G1: GNNHAR (öğrenilen graf)
# =====================================================================================================
class GNNHARL(SectorModel):
    """ŷ_i = α_i + β_i·[d, w, m]_i  +  γ_i·ReLU(Θ · Σ_j A_ij [d, w, m]_j),  A = softmax(ReLU(E₁E₂ᵀ)), köşegen yok.

    d = son dönem, w = son har_w dönem ortalaması, m = son har_m dönem ortalaması (HAR terimleri).
    GNN kısmı sıfıra giderse model sektör başına HAR'a iner.
    """
    native_name = "öğrenilen A (komşuluk, j→i)"

    def __init__(self, n_series, hidden=8, emb=10, har_w=4, har_m=13, topk=0, dropout=0.0, **_):
        super().__init__()
        N = n_series
        self.N, self.w, self.m, self.topk = N, int(har_w), int(har_m), int(topk)
        self.alpha = nn.Parameter(torch.zeros(N))
        self.beta = nn.Parameter(torch.zeros(N, 3))
        self.E1 = nn.Parameter(torch.randn(N, emb))
        self.E2 = nn.Parameter(torch.randn(N, emb))
        self.theta = nn.Linear(3, hidden)
        self.gamma = nn.Parameter(torch.zeros(N, hidden))
        self.drop = nn.Dropout(dropout)
        self.register_buffer("eye", torch.eye(N, dtype=torch.bool))

    def adj(self):
        s = F.relu(self.E1 @ self.E2.T).masked_fill(self.eye, float("-inf"))
        if self.topk and self.topk < self.N - 1:
            thr = s.topk(self.topk, dim=1).values[:, -1:]
            s = s.masked_fill(s < thr, float("-inf"))
        return torch.softmax(s, dim=1)                                   # satır i: i'nin komşu ağırlıkları

    def har(self, x):
        return torch.stack([x[:, -1], x[:, -self.w:].mean(1), x[:, -self.m:].mean(1)], dim=-1)   # [B, N, 3]

    def forward(self, x):
        V = self.har(x)
        lin = self.alpha + (V * self.beta).sum(-1)
        agg = torch.einsum("ij,bjf->bif", self.adj(), V)
        H = self.drop(F.relu(self.theta(agg)))
        return lin + (H * self.gamma).sum(-1)

    @torch.no_grad()
    def native_influence(self, X=None):
        return _offdiag_zero(self.adj().cpu().numpy())


# =====================================================================================================
# G2: AGCRN — resmi kod (LeiBAI/AGCRN, MIT), uyarlandı: destek matrisi dışarıda bir kez hesaplanıyor;
#     yönlü seçenekte A = softmax(ReLU(E₁E₂ᵀ)) (orijinal E·Eᵀ, simetrik).
# =====================================================================================================
class _AVWGCN(nn.Module):
    def __init__(self, dim_in, dim_out, cheb_k, embed_dim):
        super().__init__()
        self.cheb_k = cheb_k
        self.weights_pool = nn.Parameter(torch.empty(embed_dim, cheb_k, dim_in, dim_out))
        self.bias_pool = nn.Parameter(torch.empty(embed_dim, dim_out))

    def forward(self, x, node_embeddings, supports):
        node_num = node_embeddings.shape[0]
        support_set = [torch.eye(node_num, device=x.device), supports]
        for _ in range(2, self.cheb_k):
            support_set.append(torch.matmul(2 * supports, support_set[-1]) - support_set[-2])
        sup = torch.stack(support_set, dim=0)
        weights = torch.einsum("nd,dkio->nkio", node_embeddings, self.weights_pool)
        bias = torch.matmul(node_embeddings, self.bias_pool)
        x_g = torch.einsum("knm,bmc->bknc", sup, x).permute(0, 2, 1, 3)
        return torch.einsum("bnki,nkio->bno", x_g, weights) + bias


class _AGCRNCell(nn.Module):
    def __init__(self, node_num, dim_in, dim_out, cheb_k, embed_dim):
        super().__init__()
        self.node_num, self.hidden_dim = node_num, dim_out
        self.gate = _AVWGCN(dim_in + dim_out, 2 * dim_out, cheb_k, embed_dim)
        self.update = _AVWGCN(dim_in + dim_out, dim_out, cheb_k, embed_dim)

    def forward(self, x, state, emb, sup):
        z_r = torch.sigmoid(self.gate(torch.cat((x, state), dim=-1), emb, sup))
        z, r = torch.split(z_r, self.hidden_dim, dim=-1)
        hc = torch.tanh(self.update(torch.cat((x, z * state), dim=-1), emb, sup))
        return r * state + (1 - r) * hc


class AGCRN(SectorModel):
    native_name = "öğrenilen destek matrisi (j→i)"

    def __init__(self, n_series, rnn_units=32, emb=10, cheb_k=2, num_layers=2, directed=True, **_):
        super().__init__()
        N = n_series
        self.N, self.hid, self.directed = N, rnn_units, bool(directed)
        self.E1 = nn.Parameter(torch.randn(N, emb))
        self.E2 = nn.Parameter(torch.randn(N, emb)) if self.directed else None
        self.cells = nn.ModuleList([_AGCRNCell(N, 1 if i == 0 else rnn_units, rnn_units, cheb_k, emb)
                                    for i in range(num_layers)])
        self.end_conv = nn.Conv2d(1, 1, kernel_size=(1, rnn_units), bias=True)
        for name, p in self.named_parameters():                  # resmi Run.py ile aynı başlatma
            if name in ("E1", "E2"):
                continue
            if p.dim() > 1:
                nn.init.xavier_uniform_(p)
            else:
                nn.init.uniform_(p)

    def supports(self):
        E2 = self.E2 if self.directed else self.E1
        return F.softmax(F.relu(self.E1 @ E2.T), dim=1)

    def forward(self, x):
        B, L, N = x.shape
        sup = self.supports()
        cur = x.unsqueeze(-1)                                              # [B, L, N, 1]
        for cell in self.cells:
            state = x.new_zeros(B, N, self.hid)
            outs = []
            for t in range(L):
                state = cell(cur[:, t], state, self.E1, sup)
                outs.append(state)
            cur = torch.stack(outs, dim=1)
        out = self.end_conv(cur[:, -1:].contiguous())                      # [B, 1, N, 1]
        return out[:, 0, :, 0]

    @torch.no_grad()
    def native_influence(self, X=None):
        return _offdiag_zero(self.supports().cpu().numpy())             # x_i = Σ_j S[i, j] x_j


# =====================================================================================================
# Graph WaveNet — resmi kod (nnzhan/Graph-WaveNet, MIT), uyarlandı: yalnızca öğrenilen matris (aptonly),
#     alıcı alan pencere uzunluğuna göre (blok başına katman sayısı), son zaman adımı alınıyor.
# =====================================================================================================
class _nconv_gwn(nn.Module):
    def forward(self, x, A):
        return torch.einsum("ncvl,vw->ncwl", (x, A)).contiguous()


class _gcn_gwn(nn.Module):
    def __init__(self, c_in, c_out, dropout, support_len=1, order=2):
        super().__init__()
        self.nconv = _nconv_gwn()
        self.mlp = nn.Conv2d((order * support_len + 1) * c_in, c_out, kernel_size=(1, 1))
        self.dropout, self.order = dropout, order

    def forward(self, x, support):
        out = [x]
        for a in support:
            x1 = self.nconv(x, a)
            out.append(x1)
            for _ in range(2, self.order + 1):
                x2 = self.nconv(x1, a)
                out.append(x2)
                x1 = x2
        h = self.mlp(torch.cat(out, dim=1))
        return F.dropout(h, self.dropout, training=self.training)


class GraphWaveNet(SectorModel):
    native_name = "öğrenilen uyarlanabilir matris (j→i)"

    def __init__(self, n_series, seq=13, emb=10, dropout=0.3, residual_channels=16, dilation_channels=16,
                 skip_channels=64, end_channels=128, kernel_size=2, blocks=4, **_):
        super().__init__()
        L = int(seq)
        N = n_series
        layers = 1
        while 1 + blocks * (2 ** layers - 1) * (kernel_size - 1) < L:       # alıcı alan ≥ L
            layers += 1
        self.dropout, self.blocks, self.layers = dropout, blocks, layers
        self.nodevec1 = nn.Parameter(torch.randn(N, emb))
        self.nodevec2 = nn.Parameter(torch.randn(emb, N))
        self.start_conv = nn.Conv2d(1, residual_channels, kernel_size=(1, 1))
        self.filter_convs, self.gate_convs = nn.ModuleList(), nn.ModuleList()
        self.skip_convs, self.bn, self.gconv = nn.ModuleList(), nn.ModuleList(), nn.ModuleList()
        rf = 1
        for _ in range(blocks):
            scope, dil = kernel_size - 1, 1
            for _ in range(layers):
                self.filter_convs.append(nn.Conv2d(residual_channels, dilation_channels, (1, kernel_size), dilation=dil))
                self.gate_convs.append(nn.Conv2d(residual_channels, dilation_channels, (1, kernel_size), dilation=dil))
                self.skip_convs.append(nn.Conv2d(dilation_channels, skip_channels, (1, 1)))
                self.bn.append(nn.BatchNorm2d(residual_channels))
                self.gconv.append(_gcn_gwn(dilation_channels, residual_channels, dropout, support_len=1))
                dil *= 2
                rf += scope
                scope *= 2
        self.receptive_field = rf
        self.end_conv_1 = nn.Conv2d(skip_channels, end_channels, (1, 1), bias=True)
        self.end_conv_2 = nn.Conv2d(end_channels, 1, (1, 1), bias=True)

    def adp(self):
        return F.softmax(F.relu(self.nodevec1 @ self.nodevec2), dim=1)     # adp[v, w]: v → w

    def forward(self, x):
        inp = x.permute(0, 2, 1).unsqueeze(1)                              # [B, 1, N, L]
        if inp.size(3) < self.receptive_field:
            inp = F.pad(inp, (self.receptive_field - inp.size(3), 0, 0, 0))
        h = self.start_conv(inp)
        skip = 0
        sup = [self.adp()]
        for i in range(self.blocks * self.layers):
            residual = h
            g = torch.tanh(self.filter_convs[i](residual)) * torch.sigmoid(self.gate_convs[i](residual))
            s = self.skip_convs[i](g)
            skip = s + (skip[:, :, :, -s.size(3):] if torch.is_tensor(skip) else 0)
            h = self.gconv[i](g, sup)
            h = self.bn[i](h + residual[:, :, :, -h.size(3):])
        out = self.end_conv_2(F.relu(self.end_conv_1(F.relu(skip))))       # [B, 1, N, T']
        return out[:, 0, :, -1]

    @torch.no_grad()
    def native_influence(self, X=None):
        return _offdiag_zero(self.adp().T.cpu().numpy())


# =====================================================================================================
# G3: MTGNN — resmi kod (nnzhan/MTGNN, MIT), uyarlandı: buildA_true (graf öğreniliyor), hazır graf yok,
#     eval'de en güçlü k komşu seçimi gürültüsüz (deterministik).
# =====================================================================================================
class _nconv_mt(nn.Module):
    def forward(self, x, A):
        return torch.einsum("ncwl,vw->ncvl", (x, A)).contiguous()


class _mixprop(nn.Module):
    def __init__(self, c_in, c_out, gdep, dropout, alpha):
        super().__init__()
        self.nconv = _nconv_mt()
        self.mlp = nn.Conv2d((gdep + 1) * c_in, c_out, kernel_size=(1, 1))
        self.gdep, self.alpha = gdep, alpha

    def forward(self, x, adj):
        adj = adj + torch.eye(adj.size(0), device=x.device)
        a = adj / adj.sum(1).view(-1, 1)
        h, out = x, [x]
        for _ in range(self.gdep):
            h = self.alpha * x + (1 - self.alpha) * self.nconv(h, a)
            out.append(h)
        return self.mlp(torch.cat(out, dim=1))


class _dilated_inception(nn.Module):
    def __init__(self, cin, cout, dilation_factor=2):
        super().__init__()
        self.kernel_set = [2, 3, 6, 7]
        cout = int(cout / len(self.kernel_set))
        self.tconv = nn.ModuleList([nn.Conv2d(cin, cout, (1, k), dilation=(1, dilation_factor)) for k in self.kernel_set])

    def forward(self, x):
        xs = [conv(x) for conv in self.tconv]
        xs = [v[..., -xs[-1].size(3):] for v in xs]
        return torch.cat(xs, dim=1)


class _graph_constructor(nn.Module):
    def __init__(self, nnodes, k, dim, alpha=3):
        super().__init__()
        self.emb1, self.emb2 = nn.Embedding(nnodes, dim), nn.Embedding(nnodes, dim)
        self.lin1, self.lin2 = nn.Linear(dim, dim), nn.Linear(dim, dim)
        self.k, self.alpha = k, alpha

    def full(self, idx):
        v1 = torch.tanh(self.alpha * self.lin1(self.emb1(idx)))
        v2 = torch.tanh(self.alpha * self.lin2(self.emb2(idx)))
        a = v1 @ v2.T - v2 @ v1.T
        return F.relu(torch.tanh(self.alpha * a))

    def forward(self, idx):
        adj = self.full(idx)
        noise = torch.rand_like(adj) * 0.01 if self.training else 0.0
        _, t1 = (adj + noise).topk(self.k, 1)
        mask = torch.zeros_like(adj).scatter_(1, t1, 1.0)
        return adj * mask


class _LayerNormIdx(nn.Module):
    def __init__(self, normalized_shape, eps=1e-5):
        super().__init__()
        self.normalized_shape, self.eps = tuple(normalized_shape), eps
        self.weight = nn.Parameter(torch.ones(*normalized_shape))
        self.bias = nn.Parameter(torch.zeros(*normalized_shape))

    def forward(self, x, idx):
        return F.layer_norm(x, tuple(x.shape[1:]), self.weight[:, idx, :], self.bias[:, idx, :], self.eps)


class MTGNN(SectorModel):
    native_name = "öğrenilen tek yönlü seyrek A (j→i)"

    def __init__(self, n_series, seq=13, gcn_depth=2, dropout=0.3, subgraph_size=10, node_dim=16, conv_channels=16,
                 residual_channels=16, skip_channels=32, end_channels=64, layers=3, propalpha=0.05, tanhalpha=3, **_):
        super().__init__()
        L = int(seq)
        N = n_series
        self.N, self.dropout, self.seq_length, self.layers = N, dropout, L, layers
        self.register_buffer("idx", torch.arange(N))
        self.gc = _graph_constructor(N, min(subgraph_size, N), node_dim, alpha=tanhalpha)
        kernel_size = 7
        self.receptive_field = layers * (kernel_size - 1) + 1
        T = max(L, self.receptive_field)
        self.start_conv = nn.Conv2d(1, residual_channels, (1, 1))
        self.filter_convs, self.gate_convs = nn.ModuleList(), nn.ModuleList()
        self.skip_convs, self.gconv1, self.gconv2, self.norm = (nn.ModuleList() for _ in range(4))
        for j in range(1, layers + 1):
            rf_j = 1 + j * (kernel_size - 1)
            self.filter_convs.append(_dilated_inception(residual_channels, conv_channels, dilation_factor=1))
            self.gate_convs.append(_dilated_inception(residual_channels, conv_channels, dilation_factor=1))
            self.skip_convs.append(nn.Conv2d(conv_channels, skip_channels, (1, T - rf_j + 1)))
            self.gconv1.append(_mixprop(conv_channels, residual_channels, gcn_depth, dropout, propalpha))
            self.gconv2.append(_mixprop(conv_channels, residual_channels, gcn_depth, dropout, propalpha))
            self.norm.append(_LayerNormIdx((residual_channels, N, T - rf_j + 1)))
        self.skip0 = nn.Conv2d(1, skip_channels, (1, T), bias=True)
        self.skipE = nn.Conv2d(residual_channels, skip_channels, (1, T - self.receptive_field + 1), bias=True)
        self.end_conv_1 = nn.Conv2d(skip_channels, end_channels, (1, 1), bias=True)
        self.end_conv_2 = nn.Conv2d(end_channels, 1, (1, 1), bias=True)

    def forward(self, x):
        inp = x.permute(0, 2, 1).unsqueeze(1)                              # [B, 1, N, L]
        if self.seq_length < self.receptive_field:
            inp = F.pad(inp, (self.receptive_field - self.seq_length, 0, 0, 0))
        adp = self.gc(self.idx)
        h = self.start_conv(inp)
        skip = self.skip0(F.dropout(inp, self.dropout, training=self.training))
        for i in range(self.layers):
            residual = h
            g = torch.tanh(self.filter_convs[i](h)) * torch.sigmoid(self.gate_convs[i](h))
            g = F.dropout(g, self.dropout, training=self.training)
            skip = self.skip_convs[i](g) + skip
            h = self.gconv1[i](g, adp) + self.gconv2[i](g, adp.T)
            h = h + residual[:, :, :, -h.size(3):]
            h = self.norm[i](h, self.idx)
        skip = self.skipE(h) + skip
        out = self.end_conv_2(F.relu(self.end_conv_1(F.relu(skip))))       # [B, 1, N, 1]
        return out[:, 0, :, -1]

    @torch.no_grad()
    def native_influence(self, X=None):
        was = self.training
        self.eval()
        A = self.gc(self.idx).cpu().numpy()                                # x_i = Σ_j A[i, j] x_j
        self.train(was)
        return _offdiag_zero(A)


# =====================================================================================================
# StemGNN — makaleye ve resmi koda göre YENİDEN YAZILDI (microsoft/StemGNN'de lisans dosyası yok).
#   Değişiklikler: gizli korelasyon (dikkat) matrisi her örnek için ayrı (orijinalde yığın ortalaması),
#   Chebyshev polinomlarında T0 = I (orijinalde sıfır matris), torch.fft kullanılıyor.
# =====================================================================================================
class _GLU(nn.Module):
    def __init__(self, cin, cout):
        super().__init__()
        self.left, self.right = nn.Linear(cin, cout), nn.Linear(cin, cout)

    def forward(self, x):
        return self.left(x) * torch.sigmoid(self.right(x))


class _StemBlock(nn.Module):
    def __init__(self, T, multi, K=4, first=True):
        super().__init__()
        self.T, self.K, self.multi, self.first = T, K, multi, first
        C = multi
        self.glu_real = nn.ModuleList([_GLU(K * T, C * T), _GLU(C * T, C * T), _GLU(C * T, C * T)])
        self.glu_imag = nn.ModuleList([_GLU(K * T, C * T), _GLU(C * T, C * T), _GLU(C * T, C * T)])
        self.mix = nn.Linear(C * T, multi * T)
        self.forecast = nn.Linear(multi * T, multi * T)
        self.forecast_result = nn.Linear(multi * T, T)
        if first:
            self.backcast = nn.Linear(multi * T, T)
            self.backcast_short_cut = nn.Linear(T, T)

    def forward(self, x, cheb):                                            # x [B, N, T], cheb [B, K, N, N]
        B, N, T = x.shape
        z = torch.einsum("bknm,bmt->bknt", cheb, x)                         # graf konvolüsyonu (Chebyshev)
        f = torch.fft.fft(z, dim=-1)
        real = f.real.permute(0, 2, 1, 3).reshape(B, N, -1)
        imag = f.imag.permute(0, 2, 1, 3).reshape(B, N, -1)
        for gr, gi in zip(self.glu_real, self.glu_imag):
            real, imag = gr(real), gi(imag)
        comp = torch.complex(real.view(B, N, -1, T), imag.view(B, N, -1, T))
        g = torch.fft.ifft(comp, dim=-1).real.reshape(B, N, -1)            # [B, N, C*T]
        g = self.mix(g)
        fsrc = torch.sigmoid(self.forecast(g))
        forecast = self.forecast_result(fsrc)                               # [B, N, T]
        back = torch.sigmoid(self.backcast(g) - self.backcast_short_cut(x)) if self.first else None
        return forecast, back


class StemGNN(SectorModel):
    native_name = "gizli korelasyon matrisi (simetrik)"

    def __init__(self, n_series, seq=13, units=16, multi=3, dropout=0.5, leaky=0.2, **_):
        super().__init__()
        L = int(seq)
        self.N, self.T = n_series, L
        self.gru = nn.GRU(1, units, batch_first=True)
        self.wk = nn.Parameter(torch.empty(units, 1))
        self.wq = nn.Parameter(torch.empty(units, 1))
        nn.init.xavier_uniform_(self.wk, gain=1.414)
        nn.init.xavier_uniform_(self.wq, gain=1.414)
        self.leaky, self.drop = nn.LeakyReLU(leaky), nn.Dropout(dropout)
        self.block1 = _StemBlock(L, multi, first=True)
        self.block2 = _StemBlock(L, multi, first=False)
        self.fc = nn.Sequential(nn.Linear(L, L), nn.LeakyReLU(), nn.Linear(L, 1))

    def attention(self, x):                                                # x [B, L, N] → [B, N, N]
        B, L, N = x.shape
        _, h = self.gru(x.permute(0, 2, 1).reshape(B * N, L, 1))
        h = h[-1].view(B, N, -1)
        key, query = h @ self.wk, h @ self.wq                               # [B, N, 1]
        att = torch.softmax(self.leaky(key + query.transpose(1, 2)), dim=2)
        return self.drop(att)

    def cheb(self, att):
        B, N, _ = att.shape
        A = 0.5 * (att + att.transpose(1, 2))
        d = A.sum(2)
        dh = torch.diag_embed(1.0 / (torch.sqrt(d) + 1e-7))
        Lap = dh @ (torch.diag_embed(d) - A) @ dh
        I = torch.eye(N, device=att.device).expand(B, N, N)
        T0, T1 = I, Lap
        T2 = 2 * Lap @ T1 - T0
        T3 = 2 * Lap @ T2 - T1
        return torch.stack([T0, T1, T2, T3], dim=1), A

    def forward(self, x):
        cheb, _ = self.cheb(self.attention(x))
        X = x.permute(0, 2, 1)                                             # [B, N, T]
        f1, back = self.block1(X, cheb)
        f2, _ = self.block2(back, cheb)
        return self.fc(f1 + f2).squeeze(-1)

    @torch.no_grad()
    def native_influence(self, X=None):
        if X is None:
            return None
        acc, n = 0.0, 0
        for s in range(0, len(X), 512):
            Xb = torch.as_tensor(X[s:s + 512])
            _, A = self.cheb(self.attention(Xb))
            acc, n = acc + A.sum(0), n + len(Xb)
        return _offdiag_zero((acc / n).cpu().numpy())


# =====================================================================================================
# G4: GTS — resmi kod (chaoshangcs/GTS, Apache-2.0), uyarlandı: parametreler kurulumda oluşturuluyor,
#     ufuk 1, kNN önsel graf (BCE) cezası YOK, eval'de kenar seçimi argmax (deterministik).
#     Graf, her serinin eğitim dönemi geçmişinden çıkarılan özelliklerden öğreniliyor (resmi yöntem).
# =====================================================================================================
class _DCGRUCell(nn.Module):
    def __init__(self, input_dim, num_units, max_diffusion_step, num_nodes):
        super().__init__()
        self.N, self.U, self.K = num_nodes, num_units, max_diffusion_step
        isz = input_dim + num_units
        self.w_ru = nn.Parameter(torch.empty(isz * (self.K + 1), 2 * num_units))
        self.b_ru = nn.Parameter(torch.full((2 * num_units,), 1.0))
        self.w_c = nn.Parameter(torch.empty(isz * (self.K + 1), num_units))
        self.b_c = nn.Parameter(torch.zeros(num_units))
        nn.init.xavier_normal_(self.w_ru)
        nn.init.xavier_normal_(self.w_c)

    @staticmethod
    def random_walk(adj):
        adj = adj + torch.eye(adj.shape[0], device=adj.device)
        d_inv = 1.0 / adj.sum(1)
        d_inv = torch.where(torch.isinf(d_inv), torch.zeros_like(d_inv), d_inv)
        return torch.diag(d_inv) @ adj

    def _gconv(self, inputs, state, adj_mx, W, b):
        B = inputs.shape[0]
        x = torch.cat([inputs.view(B, self.N, -1), state.view(B, self.N, -1)], dim=2)    # [B, N, isz]
        isz = x.size(2)
        x0 = x.permute(1, 2, 0).reshape(self.N, isz * B)
        xs = [x0]
        if self.K > 0:
            x1 = adj_mx @ x0
            xs.append(x1)
            for _ in range(2, self.K + 1):
                x2 = 2 * (adj_mx @ x1) - x0
                xs.append(x2)
                x1, x0 = x2, x1
        x = torch.stack(xs, 0).reshape(self.K + 1, self.N, isz, B).permute(3, 1, 2, 0)
        x = x.reshape(B * self.N, isz * (self.K + 1))
        return (x @ W + b).reshape(B, self.N * W.shape[1])

    def forward(self, inputs, hx, adj):
        adj_mx = self.random_walk(adj).t()
        v = torch.sigmoid(self._gconv(inputs, hx, adj_mx, self.w_ru, self.b_ru)).view(-1, self.N, 2 * self.U)
        r, u = torch.split(v, self.U, dim=-1)
        r, u = r.reshape(-1, self.N * self.U), u.reshape(-1, self.N * self.U)
        c = torch.tanh(self._gconv(inputs, r * hx, adj_mx, self.w_c, self.b_c))
        return u * hx + (1.0 - u) * c


class GTS(SectorModel):
    native_name = "kenar olasılığı (j→i)"

    def __init__(self, n_series, seq=13, rnn_units=32, max_diffusion_step=2, temperature=0.5, embedding_dim=100,
                 feats="real", **_):
        super().__init__()
        L = int(seq)
        N = n_series
        self.N, self.U, self.temp = N, rnn_units, temperature
        if NODE_FEATS_PROVIDER is None:
            raise RuntimeError("GTS için NODE_FEATS_PROVIDER ayarlanmalı (eğitim dönemi serileri).")
        feats_arr = np.asarray(NODE_FEATS_PROVIDER(feats), dtype=np.float32)             # [T_train, N]
        self.register_buffer("node_feas", torch.as_tensor(feats_arr))
        T = feats_arr.shape[0]
        self.conv1 = nn.Conv1d(1, 8, 10, stride=1)
        self.conv2 = nn.Conv1d(8, 16, 10, stride=1)
        self.fc = nn.Linear(16 * (T - 18), embedding_dim)
        self.bn1, self.bn2, self.bn3 = nn.BatchNorm1d(8), nn.BatchNorm1d(16), nn.BatchNorm1d(embedding_dim)
        self.fc_out = nn.Linear(embedding_dim * 2, embedding_dim)
        self.fc_cat = nn.Linear(embedding_dim, 2)
        off = np.ones([N, N])
        rec = np.eye(N)[np.where(off)[0]]
        send = np.eye(N)[np.where(off)[1]]
        self.register_buffer("rel_rec", torch.tensor(rec, dtype=torch.float32))
        self.register_buffer("rel_send", torch.tensor(send, dtype=torch.float32))
        self.register_buffer("eye", torch.eye(N, dtype=torch.bool))
        self.enc = _DCGRUCell(1, rnn_units, max_diffusion_step, N)
        self.dec = _DCGRUCell(1, rnn_units, max_diffusion_step, N)
        self.proj = nn.Linear(rnn_units, 1)

    def edge_logits(self):
        x = self.node_feas.transpose(1, 0).reshape(self.N, 1, -1)
        x = self.bn1(F.relu(self.conv1(x)))
        x = self.bn2(F.relu(self.conv2(x)))
        x = self.bn3(F.relu(self.fc(x.reshape(self.N, -1))))
        receivers, senders = self.rel_rec @ x, self.rel_send @ x
        x = torch.relu(self.fc_out(torch.cat([senders, receivers], dim=1)))
        return self.fc_cat(x)                                              # [N*N, 2]

    def adj(self):
        logits = self.edge_logits()
        if self.training:
            a = _gumbel_softmax(logits, tau=self.temp, hard=True)[:, 0]
        else:
            a = (logits.argmax(-1) == 0).float()
        return a.reshape(self.N, self.N).masked_fill(self.eye, 0.0)         # adj[m, n]: m → n (DCGRU yayılımı)

    def forward(self, x):
        B, L, N = x.shape
        adj = self.adj()
        h = x.new_zeros(B, N * self.U)
        for t in range(L):
            h = self.enc(x[:, t, :], h, adj)
        h = self.dec(x.new_zeros(B, N), h, adj)
        return self.proj(h.view(B, N, self.U)).squeeze(-1)

    @torch.no_grad()
    def native_influence(self, X=None):
        was = self.training
        self.eval()
        p = torch.softmax(self.edge_logits(), -1)[:, 0].reshape(self.N, self.N).cpu().numpy()
        self.train(was)
        return _offdiag_zero(p.T)


# =====================================================================================================
# G5: GAT + GRU ve Temporal GAT — kendi kodumuz (Veličković vd. 2018 dikkat formülü), tam bağlantılı graf
# =====================================================================================================
class _GATLayer(nn.Module):
    """h'_i = ELU(mean_heads Σ_j α_ij W h_j), α_ij = softmax_j(LeakyReLU(a_srcᵀ W h_j + a_dstᵀ W h_i)). Tam graf."""

    def __init__(self, din, dout, heads=2, leaky=0.2, dropout=0.0):
        super().__init__()
        self.W = nn.Linear(din, heads * dout, bias=False)
        self.a_src = nn.Parameter(torch.empty(heads, dout))
        self.a_dst = nn.Parameter(torch.empty(heads, dout))
        nn.init.xavier_uniform_(self.a_src)
        nn.init.xavier_uniform_(self.a_dst)
        self.heads, self.dout, self.leaky, self.drop = heads, dout, nn.LeakyReLU(leaky), nn.Dropout(dropout)

    def forward(self, h):                                                  # h [B, N, din]
        B, N, _ = h.shape
        Wh = self.W(h).view(B, N, self.heads, self.dout)
        e = (Wh * self.a_dst).sum(-1).unsqueeze(2) + (Wh * self.a_src).sum(-1).unsqueeze(1)   # [B, N_i, N_j, H]
        alpha = torch.softmax(self.leaky(e), dim=2)
        out = torch.einsum("bijh,bjhd->bihd", self.drop(alpha), Wh).mean(2)
        return F.elu(out), alpha.mean(-1)                                  # alpha [B, i, j]


class GATGRU(SectorModel):
    """Her adımda GAT (sektörler arası), sonra düğüm başına ortak GRU (zaman)."""
    native_name = "dikkat ağırlığı α_ij (j→i)"

    def __init__(self, n_series, hidden=16, heads=2, dropout=0.1, **_):
        super().__init__()
        self.inp = nn.Linear(1, hidden)
        self.gat = _GATLayer(hidden, hidden, heads, dropout=dropout)
        self.gru = nn.GRU(1 + hidden, hidden, batch_first=True)
        self.out = nn.Linear(hidden, 1)
        self._alpha = None

    def forward(self, x):
        B, L, N = x.shape
        z, alpha = self.gat(self.inp(x.reshape(B * L, N, 1)))               # [B*L, N, hid]
        z = z.view(B, L, N, -1)
        self._alpha = alpha.view(B, L, N, N).mean(1)
        seq = torch.cat([x.unsqueeze(-1), z], dim=-1).permute(0, 2, 1, 3).reshape(B * N, L, -1)
        _, h = self.gru(seq)
        return self.out(h[-1]).view(B, N)

    @torch.no_grad()
    def native_influence(self, X=None):
        if X is None:
            return None
        acc, n = 0.0, 0
        for s in range(0, len(X), 512):
            Xb = torch.as_tensor(X[s:s + 512])
            self.forward(Xb)
            acc, n = acc + self._alpha.sum(0), n + len(Xb)
        return _offdiag_zero((acc / n).cpu().numpy())


class TemporalGAT(SectorModel):
    """Önce her sektörün geçmişi ortak GRU ile kodlanır, sonra sektörler arası GAT; ŷ_i = f([h_i, g_i])."""
    native_name = "dikkat ağırlığı α_ij (j→i)"

    def __init__(self, n_series, hidden=16, heads=2, dropout=0.1, **_):
        super().__init__()
        self.gru = nn.GRU(1, hidden, batch_first=True)
        self.gat = _GATLayer(hidden, hidden, heads, dropout=dropout)
        self.out = nn.Linear(2 * hidden, 1)
        self._alpha = None

    def forward(self, x):
        B, L, N = x.shape
        _, h = self.gru(x.permute(0, 2, 1).reshape(B * N, L, 1))
        h = h[-1].view(B, N, -1)
        g, alpha = self.gat(h)
        self._alpha = alpha
        return self.out(torch.cat([h, g], dim=-1)).squeeze(-1)

    native_influence = GATGRU.native_influence


# =====================================================================================================
# NRI — resmi kod (ethanfetaya/NRI, MIT): MLPEncoder (faktör graf) + RNNDecoder, uyarlandı:
#   kod çözücü pencerenin L adımını okuyup L+1'i tahmin ediyor; ceza = KL(kenar | tekdüze) + ara adım
#   yeniden kurma hatası (NRI'nin kendi amacı). Eğitimde yumuşak Gumbel örnekleme, eval'de olasılıklar.
# =====================================================================================================
class _NRIMLP(nn.Module):
    def __init__(self, n_in, n_hid, n_out, do_prob=0.0):
        super().__init__()
        self.fc1, self.fc2 = nn.Linear(n_in, n_hid), nn.Linear(n_hid, n_out)
        self.bn = nn.BatchNorm1d(n_out)
        self.p = do_prob
        for m in (self.fc1, self.fc2):
            nn.init.xavier_normal_(m.weight)
            m.bias.data.fill_(0.1)

    def forward(self, x):
        h = F.elu(self.fc1(x))
        h = F.dropout(h, self.p, training=self.training)
        h = F.elu(self.fc2(h))
        return self.bn(h.reshape(-1, h.size(-1))).view(h.shape)


def _rel_matrices(N):
    off = np.ones([N, N]) - np.eye(N)
    rec = np.eye(N)[np.where(off)[0]]
    send = np.eye(N)[np.where(off)[1]]
    return torch.tensor(rec, dtype=torch.float32), torch.tensor(send, dtype=torch.float32)


class _NRIEncoder(nn.Module):
    def __init__(self, n_in, n_hid, n_out, do_prob=0.0):
        super().__init__()
        self.mlp1 = _NRIMLP(n_in, n_hid, n_hid, do_prob)
        self.mlp2 = _NRIMLP(n_hid * 2, n_hid, n_hid, do_prob)
        self.mlp3 = _NRIMLP(n_hid, n_hid, n_hid, do_prob)
        self.mlp4 = _NRIMLP(n_hid * 3, n_hid, n_hid, do_prob)
        self.fc_out = nn.Linear(n_hid, n_out)

    def forward(self, x, rel_rec, rel_send):                               # x [B, N, F]
        x = self.mlp1(x)
        e = self.mlp2(torch.cat([rel_send @ x, rel_rec @ x], dim=2))
        skip = e
        n = self.mlp3((rel_rec.t() @ e) / e.size(1))
        e = self.mlp4(torch.cat([rel_send @ n, rel_rec @ n, skip], dim=2))
        return self.fc_out(e)                                              # [B, E, edge_types]


class _NRIRNNDecoder(nn.Module):
    def __init__(self, n_in_node, edge_types, n_hid, do_prob=0.0, skip_first=True):
        super().__init__()
        self.msg_fc1 = nn.ModuleList([nn.Linear(2 * n_hid, n_hid) for _ in range(edge_types)])
        self.msg_fc2 = nn.ModuleList([nn.Linear(n_hid, n_hid) for _ in range(edge_types)])
        self.n_hid, self.skip_first, self.p = n_hid, skip_first, do_prob
        self.hidden_r = nn.Linear(n_hid, n_hid, bias=False)
        self.hidden_i = nn.Linear(n_hid, n_hid, bias=False)
        self.hidden_h = nn.Linear(n_hid, n_hid, bias=False)
        self.input_r = nn.Linear(n_in_node, n_hid)
        self.input_i = nn.Linear(n_in_node, n_hid)
        self.input_n = nn.Linear(n_in_node, n_hid)
        self.out_fc1, self.out_fc2 = nn.Linear(n_hid, n_hid), nn.Linear(n_hid, n_hid)
        self.out_fc3 = nn.Linear(n_hid, n_in_node)

    def step(self, ins, rel_rec, rel_send, rel_type, hidden):
        pre = torch.cat([rel_send @ hidden, rel_rec @ hidden], dim=-1)
        start = 1 if self.skip_first else 0
        norm = float(len(self.msg_fc2) - start)
        msgs = 0.0
        for i in range(start, len(self.msg_fc2)):
            m = torch.tanh(self.msg_fc1[i](pre))
            m = F.dropout(m, p=self.p, training=self.training)
            m = torch.tanh(self.msg_fc2[i](m)) * rel_type[:, :, i:i + 1]
            msgs = msgs + m / norm
        agg = (msgs.transpose(-2, -1) @ rel_rec).transpose(-2, -1) / ins.size(1)
        r = torch.sigmoid(self.input_r(ins) + self.hidden_r(agg))
        i = torch.sigmoid(self.input_i(ins) + self.hidden_i(agg))
        n = torch.tanh(self.input_n(ins) + r * self.hidden_h(agg))
        hidden = (1 - i) * n + i * hidden
        pred = F.dropout(F.relu(self.out_fc1(hidden)), p=self.p, training=self.training)
        pred = F.dropout(F.relu(self.out_fc2(pred)), p=self.p, training=self.training)
        return ins + self.out_fc3(pred), hidden


def _kl_uniform(prob, n_nodes, edge_types, eps=1e-16):
    return (prob * torch.log(prob + eps)).sum() / (n_nodes * prob.size(0)) + math.log(edge_types) * prob.size(1) / n_nodes


class NRI(SectorModel):
    native_name = "kenar olasılığı (j→i)"

    def __init__(self, n_series, seq=13, n_hid=16, edge_types=2, tau=0.5, kl_weight=1e-3, recon_weight=1.0,
                 dropout=0.0, **_):
        super().__init__()
        L = int(seq)
        N = n_series
        self.N, self.tau, self.kl_w, self.rec_w, self.et = N, tau, kl_weight, recon_weight, edge_types
        rr, rs = _rel_matrices(N)
        self.register_buffer("rel_rec", rr)
        self.register_buffer("rel_send", rs)
        self.encoder = _NRIEncoder(L, n_hid, edge_types, dropout)
        self.decoder = _NRIRNNDecoder(1, edge_types, n_hid, dropout, skip_first=True)
        self._pen = torch.zeros(())
        self.eval_chunk = 256

    def edges(self, x):                                                    # x [B, L, N] → prob [B, E, K]
        logits = self.encoder(x.permute(0, 2, 1), self.rel_rec, self.rel_send)
        prob = torch.softmax(logits, -1)
        rel = _gumbel_softmax(logits, tau=self.tau, hard=False) if self.training else prob
        return rel, prob

    def forward(self, x):
        if not self.training and x.shape[0] > self.eval_chunk:
            return torch.cat([self.forward(x[s:s + self.eval_chunk]) for s in range(0, x.shape[0], self.eval_chunk)])
        B, L, N = x.shape
        rel, prob = self.edges(x)
        hidden = x.new_zeros(B, N, self.decoder.n_hid)
        preds = []
        for t in range(L):
            p, hidden = self.decoder.step(x[:, t, :].unsqueeze(-1), self.rel_rec, self.rel_send, rel, hidden)
            preds.append(p.squeeze(-1))
        preds = torch.stack(preds, 1)                                      # preds[:, t] = x[t+1] tahmini
        if self.training:
            recon = ((preds[:, :-1] - x[:, 1:]) ** 2).mean() if L > 1 else x.new_zeros(())
            self._pen = self.rec_w * recon + self.kl_w * _kl_uniform(prob, N, self.et)
        return preds[:, -1]

    def penalty(self):
        return self._pen

    @torch.no_grad()
    def native_influence(self, X=None):
        if X is None:
            return None
        acc, n = 0.0, 0
        for s in range(0, len(X), 256):
            Xb = torch.as_tensor(X[s:s + 256])
            _, prob = self.edges(Xb)
            acc, n = acc + prob[:, :, 1].sum(0), n + len(Xb)
        p = (acc / n).cpu().numpy()
        W = np.zeros((self.N, self.N))
        rec = self.rel_rec.argmax(1).cpu().numpy()
        send = self.rel_send.argmax(1).cpu().numpy()
        W[rec, send] = p                                                    # mesaj göndericiden (j) alıcıya (i)
        return W


class DNRI(NRI):
    """dNRI (Graber & Schwing 2020) sadeleştirilmiş: her zaman adımı için ayrı graf, yalnızca geçmişten
    (ileri LSTM = dNRI'nin önsel ağı). Orijinaldeki geleceği gören sonsal kodlayıcı kullanılmıyor."""
    native_name = "zamanla değişen kenar olasılığı, ortalama (j→i)"

    def __init__(self, n_series, seq=13, n_hid=16, edge_types=2, tau=0.5, kl_weight=1e-3, recon_weight=1.0,
                 dropout=0.0, **_):
        super().__init__(n_series, seq=seq, n_hid=n_hid, edge_types=edge_types, tau=tau, kl_weight=kl_weight,
                         recon_weight=recon_weight, dropout=dropout)
        self.encoder = None
        self.node_mlp = _NRIMLP(1, n_hid, n_hid)
        self.edge_mlp = _NRIMLP(2 * n_hid, n_hid, n_hid)
        self.edge_lstm = nn.LSTM(n_hid, n_hid, batch_first=True)
        self.edge_out = nn.Linear(n_hid, edge_types)
        self.eval_chunk = 64

    def edges_t(self, x):                                                  # → logits [B, L, E, K]
        B, L, N = x.shape
        nodes = self.node_mlp(x.reshape(B * L, N, 1))                       # [B*L, N, h]
        e = self.edge_mlp(torch.cat([self.rel_send @ nodes, self.rel_rec @ nodes], dim=2))  # [B*L, E, h]
        E = e.size(1)
        e = e.view(B, L, E, -1).permute(0, 2, 1, 3).reshape(B * E, L, -1)
        out, _ = self.edge_lstm(e)
        return self.edge_out(out).view(B, E, L, -1).permute(0, 2, 1, 3)

    def forward(self, x):
        if not self.training and x.shape[0] > self.eval_chunk:
            return torch.cat([self.forward(x[s:s + self.eval_chunk]) for s in range(0, x.shape[0], self.eval_chunk)])
        B, L, N = x.shape
        logits = self.edges_t(x)
        prob = torch.softmax(logits, -1)
        rel = _gumbel_softmax(logits, tau=self.tau, hard=False) if self.training else prob
        hidden = x.new_zeros(B, N, self.decoder.n_hid)
        preds = []
        for t in range(L):
            p, hidden = self.decoder.step(x[:, t, :].unsqueeze(-1), self.rel_rec, self.rel_send, rel[:, t], hidden)
            preds.append(p.squeeze(-1))
        preds = torch.stack(preds, 1)
        if self.training:
            recon = ((preds[:, :-1] - x[:, 1:]) ** 2).mean() if L > 1 else x.new_zeros(())
            kl = _kl_uniform(prob.reshape(B * L, -1, self.et), N, self.et)
            self._pen = self.rec_w * recon + self.kl_w * kl
        return preds[:, -1]

    @torch.no_grad()
    def native_influence(self, X=None):
        if X is None:
            return None
        acc, n = 0.0, 0
        for s in range(0, len(X), 64):
            Xb = torch.as_tensor(X[s:s + 64])
            prob = torch.softmax(self.edges_t(Xb), -1)[..., 1]              # [B, L, E]
            acc, n = acc + prob[:, -1].sum(0), n + len(Xb)                  # son adımın grafı (tahmini belirleyen)
        p = (acc / n).cpu().numpy()
        W = np.zeros((self.N, self.N))
        W[self.rel_rec.argmax(1).cpu().numpy(), self.rel_send.argmax(1).cpu().numpy()] = p
        return W


# =====================================================================================================
# CUTS+ çekirdeği — resmi kod (jarrycyx/UNN/CUTS_Plus, MIT): CUTS_Plus_Net (MPNN'li GRU) + öğrenilen
#   nedensel matris G = sigmoid(GT), L1 seyreklik cezası. Uyarlandı: tek aşamalı ortak eğitim (orijinalde
#   veri tahmini ve graf adımları dönüşümlü), gruplama yok (49 düğüm küçük), Gumbel-sigmoid düz geçişli örnekleme;
#   eval'de olasılıklar (deterministik). einops kullanılmadan yazıldı.
# =====================================================================================================
class _MPNN(nn.Module):
    def __init__(self, c_in, c_out):
        super().__init__()
        self.mlp = nn.Conv1d(c_in, c_out, kernel_size=1)

    def forward(self, x, graph):                                           # x [B, C, N], graph [B, N_src, N_dst]
        B, C, N = x.shape
        msg = x.unsqueeze(-1) * graph.unsqueeze(1)                         # [B, C, m, n]
        return self.mlp(msg.reshape(B, C * N, N))


class _CUTSGRUCell(nn.Module):
    def __init__(self, d_in, units, n_nodes):
        super().__init__()
        c = d_in * n_nodes
        self.forget_gate, self.update_gate, self.c_gate = _MPNN(c, units), _MPNN(c, units), _MPNN(c, units)

    def forward(self, x, h, adj):
        r = torch.sigmoid(self.forget_gate(x, adj))
        u = torch.sigmoid(self.update_gate(x, adj))
        c = torch.tanh(self.c_gate(x, adj))
        return u * h + (1.0 - u) * c


class CUTSPlus(SectorModel):
    native_name = "öğrenilen nedensel olasılık sigmoid(GT) (j→i)"

    def __init__(self, n_series, hidden=32, lam=0.1, tau=1.0, **_):
        super().__init__()
        N = n_series
        self.N, self.lam, self.tau, self.hid = N, lam, tau, hidden
        self.GT = nn.Parameter(torch.zeros(N, N))                          # GT[m, n]: m → n
        self.cell = _CUTSGRUCell(1, hidden, N)
        self.h0 = nn.Parameter(torch.zeros(hidden, N))
        self.enc1 = nn.Conv1d(hidden, hidden, 1)
        self.enc2 = nn.Conv1d(2 * hidden, hidden, 1)
        self.dec_w = nn.Parameter(torch.empty(N, 2 * hidden))              # LocalConv1D: düğüme özgü çıktı
        self.dec_b = nn.Parameter(torch.zeros(N))
        nn.init.xavier_uniform_(self.dec_w)
        self.act = nn.LeakyReLU()

    def graph(self, B):
        p = torch.sigmoid(self.GT)
        if not self.training:
            return p.expand(B, -1, -1)
        logits = torch.stack([p, 1 - p], -1).clamp_min(1e-6).log().expand(B, -1, -1, -1)
        return F.gumbel_softmax(logits, tau=self.tau, hard=True, dim=-1)[..., 0]

    def forward(self, x):
        B, L, N = x.shape
        g = self.graph(B)
        h = self.h0.expand(B, -1, -1)
        for t in range(L):
            h = self.cell(x[:, t, :].unsqueeze(1), h, g)
        r = self.act(self.enc1(h))
        r = self.act(self.enc2(torch.cat([r, h], dim=1)))
        r = torch.cat([r, h], dim=1)                                       # [B, 2h, N]
        return torch.einsum("bcn,nc->bn", r, self.dec_w) + self.dec_b

    def penalty(self):
        return self.lam * torch.sigmoid(self.GT).abs().sum() / (self.N * self.N)

    @torch.no_grad()
    def native_influence(self, X=None):
        return _offdiag_zero(torch.sigmoid(self.GT).T.cpu().numpy())


GRAPH_MODELS = {
    "gnnhar": (GNNHARL, "G1 GNNHAR (öğrenilen graf)"),
    "agcrn": (AGCRN, "G2 AGCRN"),
    "gwnet": (GraphWaveNet, "Graph WaveNet"),
    "mtgnn": (MTGNN, "G3 MTGNN"),
    "stemgnn": (StemGNN, "StemGNN"),
    "gts": (GTS, "G4 GTS"),
    "gatgru": (GATGRU, "G5 GAT + GRU"),
    "tgat": (TemporalGAT, "Temporal GAT"),
    "nri": (NRI, "NRI"),
    "dnri": (DNRI, "dNRI (sade)"),
    "cuts": (CUTSPlus, "CUTS+"),
}


def register():
    """Graf modellerini LSTM çerçevesinin model kaydına ekler (mevcut kayıtlar değişmez)."""
    from sektorgraf.dl import models as M
    for k, (cls, title) in GRAPH_MODELS.items():
        M.REGISTRY.setdefault(k, (cls, {}))
        M.TITLES.setdefault(k, title)


# =====================================================================================================
# Piyasa düğümü: 50. düğüm = 49 sektörün (ölçeklenmiş) log RV ortalaması; kenarları iç model öğrenir.
# Kaynak aynı ham veri (yeni veri yok). Tahmin ve kayıp yalnızca 49 sektörde.
# =====================================================================================================
class MarketNode(SectorModel):
    native_name = "öğrenilen ağ, sektörler arası kısım (piyasa düğümü ayrı)"

    def __init__(self, n_series, base="gts", **hp):
        super().__init__()
        cls = GRAPH_MODELS[base][0]
        if base == "gts":
            hp = {**hp, "feats": f"{hp.get('feats', 'real')}+piyasa"}
        self.N = n_series
        self.inner = cls(n_series + 1, **hp)

    @staticmethod
    def add_market(x):
        return torch.cat([x, x.mean(-1, keepdim=True)], dim=-1)

    def forward(self, x):
        return self.inner(self.add_market(x))[:, : self.N]

    def penalty(self):
        return self.inner.penalty()

    @torch.no_grad()
    def native_full(self, X):
        return self.inner.native_influence(self.add_market(torch.as_tensor(X)).numpy())

    @torch.no_grad()
    def native_influence(self, X=None):
        if X is None:
            return None
        W = self.native_full(X)
        return None if W is None else W[: self.N, : self.N]


def register_market():
    from sektorgraf.dl import models as M
    register()
    for k in ("gts", "gatgru", "tgat", "stemgnn"):
        M.REGISTRY.setdefault(f"{k}_p", (MarketNode, {"base": k}))
        M.TITLES.setdefault(f"{k}_p", GRAPH_MODELS[k][1] + " + piyasa düğümü")

"""Transformer modelleri: iTransformer (Liu ve ark. 2024), iT-öz (dikkat yalnızca kendine), PatchTST (Nie ve ark. 2023).

Plan: bulgular_melik/14_plan_transformer.md

iTransformer: her seri (sektör ya da MKT) bir token. Token = L haftalık serinin doğrusal gömmesi (L → d, bütün
token'larda ortak). Dikkat token'lar (sektörler) arasında çalışır; token sırası için konum kodlaması yoktur, bu yüzden
model token sırasına göre eşdeğişkendir. Plasebo akışı: token i kendi bilgisini gerçek seriden, diğer token'ların
anahtar ve değerlerini zamanda kaydırılmış serilerden alır (iki akış, aynı ağırlıklar).
PatchTST: kanal bağımsız; her seri 4 haftalık yamalara bölünür, dikkat yamalar (zaman) arasında çalışır.
"""

import torch
from torch import nn


class Dikkat(nn.Module):
    def __init__(self, d, bas, dropout):
        super().__init__()
        self.bas, self.dh = bas, d // bas
        self.q, self.k, self.v, self.o = (nn.Linear(d, d) for _ in range(4))
        self.drop = nn.Dropout(dropout)

    def _b(self, x):  # B × T × d → B × bas × T × dh
        B, T, _ = x.shape
        return x.view(B, T, self.bas, self.dh).transpose(1, 2)

    def _birlestir(self, x):
        B, _, T, _ = x.shape
        return x.transpose(1, 2).reshape(B, T, -1)

    def forward(self, x, oz=False, kv=None):
        """x: B × T × d. kv: plasebo için kaydırılmış akış (köşegen dışı anahtar/değer). Dönüş: (çıktı, dikkat B×T×T)."""
        Q, Kt, Vt = self._b(self.q(x)), self._b(self.k(x)), self._b(self.v(x))
        T = x.shape[1]
        I = torch.eye(T, dtype=torch.bool, device=x.device)
        olcek = self.dh ** -0.5
        if kv is None:
            S = Q @ Kt.transpose(-1, -2) * olcek
            if oz:
                S = S.masked_fill(~I, float("-inf"))
            A = S.softmax(-1)
            out = A @ Vt
        else:
            Kk, Vk = self._b(self.k(kv)), self._b(self.v(kv))
            Sk = Q @ Kk.transpose(-1, -2) * olcek
            sd = (Q * Kt).sum(-1) * olcek
            S = torch.where(I, torch.diag_embed(sd), Sk)
            A = S.softmax(-1)
            out = (A.masked_fill(I, 0.0)) @ Vk + torch.diagonal(A, dim1=-2, dim2=-1).unsqueeze(-1) * Vt
        return self.drop(self.o(self._birlestir(out))), A.mean(1)


class Blok(nn.Module):
    def __init__(self, d, bas, dropout):
        super().__init__()
        self.ln1, self.ln2 = nn.LayerNorm(d), nn.LayerNorm(d)
        self.att = Dikkat(d, bas, dropout)
        self.ffn = nn.Sequential(nn.Linear(d, 2 * d), nn.GELU(), nn.Dropout(dropout), nn.Linear(2 * d, d))
        self.drop = nn.Dropout(dropout)

    def forward(self, x, oz=False, kv=None):
        a, A = self.att(self.ln1(x), oz, None if kv is None else self.ln1(kv))
        x = x + a
        return x + self.drop(self.ffn(self.ln2(x))), A


class ITransformer(nn.Module):
    def __init__(self, n_tok, L, d, katman, bas=4, dropout=0.2, oz=False):
        super().__init__()
        self.n_tok, self.oz = n_tok, oz
        self.gom = nn.Linear(L, d)
        self.bloklar = nn.ModuleList(Blok(d, bas, dropout) for _ in range(katman))
        self.ln = nn.LayerNorm(d)
        self.cikis = nn.Linear(d, 1)

    def forward(self, x, x_kayik=None, dikkat_don=False):
        """x: B × L × n_tok → B × n_tok."""
        h = self.gom(x.transpose(1, 2))
        hk = None if x_kayik is None else self.gom(x_kayik.transpose(1, 2))
        A = None
        for b in self.bloklar:
            if hk is None:
                h, A = b(h, self.oz)
            else:
                h_yeni, A = b(h, kv=hk)
                hk, _ = b(hk)
                h = h_yeni
        out = self.cikis(self.ln(h)).squeeze(-1)
        return (out, A) if dikkat_don else out


class PatchTST(nn.Module):
    def __init__(self, L, d, katman, bas=4, dropout=0.2, yama=4):
        super().__init__()
        self.yama, self.P = yama, L // yama
        self.gom = nn.Linear(yama, d)
        self.konum = nn.Parameter(torch.randn(self.P, d) * 0.02)
        self.bloklar = nn.ModuleList(Blok(d, bas, dropout) for _ in range(katman))
        self.ln = nn.LayerNorm(d)
        self.cikis = nn.Linear(self.P * d, 1)

    def forward(self, x):
        """x: B × L × n → B × n (her seri ayrı, ağırlıklar ortak)."""
        B, _, n = x.shape
        z = x[:, -self.P * self.yama:, :].transpose(1, 2).reshape(B * n, self.P, self.yama)
        h = self.gom(z) + self.konum
        for b in self.bloklar:
            h, _ = b(h)
        return self.cikis(self.ln(h).reshape(B * n, -1)).view(B, n)

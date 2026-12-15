"""Hocanın önerisi: her hafta için o haftanın aktif olaylarını içeren tek bir özet metin, metnin cümle embedding'i.

Model: sentence-transformers/all-MiniLM-L6-v2 (384 boyut, en çok 256 token; uzun metin kesilir, kaç metnin
kesildiği yazdırılır).

Metne yalnız olay adı, türü ve etkilediği sektörler girer. `aciklama` sütunu GİRMEZ: LLM açıklamaları bazen olayın
sonucunu anlatıyor ("Dow falls 22.6%", "apple demand collapses"), bu look-ahead olur.

İki metin türü:
  ortak  : hafta başına bir metin (bütün aktif olaylar), bütün düğümler için aynı
  sektor : düğüm başına bir metin (yalnız o düğümün sektör(ler)ini doğrudan vuran aktif olaylar); 49 sektör ve
           12 grup paneli için ayrı (grup metni = gruptaki herhangi bir sektörü vuran olaylar). Other: hiç olay yok.
Aktif olay ve hafta tanımı ozellik_uret.py ile aynı (başlangıç haftası dahil K hafta).

Çıktı: veri/emb_K{K}.npz
  E          : U × 384, tekil metinlerin embedding'i (normalize)
  metinler   : U tekil metin
  ortak      : T, haftanın metninin E'deki satırı
  sektor49   : T × 49, sütun sırası oynaklık dosyasıyla aynı
  grup12     : T × 12, sütun sırası GRUPLAR ile aynı
  tarih      : T hafta etiketi
Çalıştırma (bu klasörden): ../../.venv/bin/python embedding_uret.py
"""

import numpy as np
import pandas as pd
from sentence_transformers import SentenceTransformer

from ortak import GRUPLAR, SEKTOR_ADI, VERI
from ozellik_uret import PENCERELER, aktif_matris
from sektorgraf.config import load_config
from sektorgraf.data.splits import load_processed

MODEL = "sentence-transformers/all-MiniLM-L6-v2"
BOS = "No major event this week."


def olay_parcasi(r):
    if r.sektorler:
        sek = ", ".join(SEKTOR_ADI[s] for s in r.sektorler.split(";"))
    else:
        sek = "the whole market"
    return f"{r.ad} ({r.tur.replace('_', ' ')}; affects {sek})"


def metin(olaylar):
    if olaylar.empty:
        return BOS
    return "Events this week: " + "; ".join(olay_parcasi(r) for r in olaylar.itertuples()) + "."


def main():
    olaylar = pd.read_csv(VERI / "olaylar.csv", dtype=str).fillna("")
    sutunlar = list(load_processed(load_config(), "oynaklik_rv_ff3_haftalik_1985.csv").drop(columns="n_gun").columns)
    etiketler = load_processed(load_config(), "oynaklik_rv_ff3_haftalik_1985.csv").index
    vurulan = olaylar.sektorler.str.split(";")
    model = SentenceTransformer(MODEL)
    for K in PENCERELER:
        A = aktif_matris(olaylar, etiketler, K)
        tekil, ortak = {}, []

        def kod(t):
            return tekil.setdefault(t, len(tekil))

        sektor_maske = {s: vurulan.apply(lambda x, s=s: s in x).to_numpy() for s in SEKTOR_ADI}
        grup_maske = {g: np.any([sektor_maske[s] for s in ss], axis=0) for g, (_, ss) in GRUPLAR.items()}
        s49 = np.zeros((len(etiketler), len(sutunlar)), int)
        g12 = np.zeros((len(etiketler), len(GRUPLAR)), int)
        for j in range(len(etiketler)):
            a = A[:, j]
            ortak.append(kod(metin(olaylar[a])))
            for i, s in enumerate(sutunlar):
                s49[j, i] = kod(metin(olaylar[a & sektor_maske[s]])) if s in sektor_maske else kod(BOS)
            for i, g in enumerate(GRUPLAR):
                g12[j, i] = kod(metin(olaylar[a & grup_maske[g]]))
        metinler = list(tekil)
        uzun = sum(len(model.tokenizer(t)["input_ids"]) > model.max_seq_length for t in metinler)
        E = model.encode(metinler, batch_size=64, normalize_embeddings=True, show_progress_bar=False)
        np.savez_compressed(VERI / f"emb_K{K}.npz", E=E, metinler=np.array(metinler), ortak=np.array(ortak),
                            sektor49=s49, grup12=g12, tarih=etiketler.values.astype("datetime64[D]"))
        print(f"K={K:2d}: {len(metinler)} tekil metin, {uzun} tanesi {model.max_seq_length} tokendan uzun (kesildi)")


if __name__ == "__main__":
    main()

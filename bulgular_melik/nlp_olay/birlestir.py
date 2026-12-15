"""LLM cevaplarını denetler ve birleştirir; doğrulama sonuçlarını uygular.

Çalıştırma (bu klasörden):
    ../../.venv/bin/python birlestir.py          # ham_cevaplar/*.json -> veri/olaylar_aday.csv
    ../../.venv/bin/python birlestir.py --son    # + dogrulama/dogrulama.csv -> veri/olaylar.csv

Doğrulama dosyasındaki `durum` değerleri:
    dogru           tarih ve içerik bağımsız kaynakla uyuşuyor
    duzeltildi      olay gerçek, tarih `dogru_baslangic` ile düzeltildi
    dogrulanamadi   bağımsız kaynak bulunamadı; son listeye girmez
    yanlis          olay ya da tarih kaynakla çelişiyor; son listeye girmez
"""

import json
import sys

import pandas as pd

from ortak import (ALANLAR, BASLANGIC_MAX, BASLANGIC_MIN, DOGRULAMA, GRUPLAR, HAM, KAPSAMLAR,
                   SEKTOR_ADI, TURLER, VERI)

URETEN = "claude-opus-5-5 (sohbet içinde, 11.12.2026)"
GECERLI_DURUM = {"dogru", "duzeltildi", "dogrulanamadi", "yanlis"}


def tarih_mi(s):
    try:
        pd.Timestamp(s)
        return len(s) == 10
    except ValueError:
        return False


def denetle(olay, dosya):
    hatalar = []
    eksik = [a for a in ALANLAR if a not in olay]
    if eksik:
        return [f"eksik alan: {eksik}"]
    if not tarih_mi(olay["baslangic"]):
        hatalar.append(f"başlangıç tarihi geçersiz: {olay['baslangic']}")
    elif not BASLANGIC_MIN <= olay["baslangic"] <= BASLANGIC_MAX:
        hatalar.append(f"başlangıç dönem dışında: {olay['baslangic']}")
    if olay["bitis"] and (not tarih_mi(olay["bitis"]) or olay["bitis"] < olay["baslangic"]):
        hatalar.append(f"bitiş geçersiz: {olay['bitis']}")
    if olay["tur"] not in TURLER:
        hatalar.append(f"tür geçersiz: {olay['tur']}")
    if olay["kapsam"] not in KAPSAMLAR:
        hatalar.append(f"kapsam geçersiz: {olay['kapsam']}")
    yanlis_sektor = [s for s in olay["sektorler"] if s not in SEKTOR_ADI]
    if yanlis_sektor:
        hatalar.append(f"bilinmeyen sektör: {yanlis_sektor}")
    if olay["kaynak_grup"] and olay["kaynak_grup"] not in GRUPLAR:
        hatalar.append(f"kaynak grup geçersiz: {olay['kaynak_grup']}")
    if dosya != "genel" and olay["kaynak_grup"] not in ("", dosya):
        hatalar.append(f"kaynak grup ({olay['kaynak_grup']}) dosyayla ({dosya}) uyuşmuyor")
    return hatalar


def adaylari_oku():
    satirlar, hatali = [], 0
    for yol in sorted(HAM.glob("*.json")):
        for olay in json.loads(yol.read_text(encoding="utf-8")):
            hatalar = denetle(olay, yol.stem)
            if hatalar:
                hatali += 1
                print(f"[{yol.stem}] {olay.get('olay_id')}: " + "; ".join(hatalar))
                continue
            satir = {a: olay[a] for a in ALANLAR}
            satir["sektorler"] = ";".join(olay["sektorler"])
            satir["istem"] = yol.stem
            satir["ureten"] = URETEN
            satirlar.append(satir)
    df = pd.DataFrame(satirlar)
    tekrar = df[df.olay_id.duplicated(keep=False)]
    if len(tekrar):
        raise SystemExit(f"tekrarlanan olay_id: {sorted(set(tekrar.olay_id))}")
    if hatali:
        raise SystemExit(f"{hatali} olay denetimden geçmedi")
    return df.sort_values("baslangic").reset_index(drop=True)


def main():
    VERI.mkdir(exist_ok=True)
    aday = adaylari_oku()
    aday.to_csv(VERI / "olaylar_aday.csv", index=False)
    print(f"{len(aday)} aday olay -> veri/olaylar_aday.csv")
    print(aday.groupby("istem").size().to_string())

    if "--son" not in sys.argv:
        return

    dog = pd.read_csv(DOGRULAMA / "dogrulama.csv", dtype=str).fillna("")
    bilinmeyen = set(dog.durum) - GECERLI_DURUM
    if bilinmeyen:
        raise SystemExit(f"geçersiz durum: {bilinmeyen}")
    eksik = sorted(set(aday.olay_id) - set(dog.olay_id))
    if eksik:
        raise SystemExit(f"doğrulanmamış {len(eksik)} olay var: {eksik[:10]} ...")

    son = aday.merge(dog[["olay_id", "durum", "dogru_baslangic", "kaynak_url", "dogrulama_notu"]],
                     on="olay_id", how="left")
    duz = son.durum == "duzeltildi"
    if (son.loc[duz, "dogru_baslangic"] == "").any():
        raise SystemExit("'duzeltildi' olaylarında dogru_baslangic boş olamaz")
    son["llm_baslangic"] = son.baslangic
    son.loc[duz, "baslangic"] = son.loc[duz, "dogru_baslangic"]
    son = son[son.durum.isin(["dogru", "duzeltildi"])].drop(columns="dogru_baslangic")
    son = son.sort_values("baslangic").reset_index(drop=True)
    son.to_csv(VERI / "olaylar.csv", index=False)
    print(f"\nDoğrulama: {dog.durum.value_counts().to_dict()}")
    print(f"{len(son)} doğrulanmış olay -> veri/olaylar.csv")


if __name__ == "__main__":
    main()

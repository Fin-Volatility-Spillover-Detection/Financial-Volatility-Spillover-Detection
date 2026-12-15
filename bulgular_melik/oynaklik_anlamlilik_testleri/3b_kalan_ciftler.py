"""S4 eki: ortak oynaklık kontrolünden sonra hem eğitimde hem testte ayakta kalan çiftler ve çoklu plasebo kaydırması."""

import importlib.util

import pandas as pd

from yardimci import GIRDILER, HERE, OUT

_spec = importlib.util.spec_from_file_location("ciftler", HERE / "3_ikili_ciftler.py")
c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(c)

KAYDIRMALAR = (52, 104, 208, 312, 520)

if __name__ == "__main__":
    pd.set_option("display.width", 200)
    sat = []
    for g in GIRDILER:
        for k in KAYDIRMALAR:
            sat.append({"girdi": g, "kaydirma": k, **c.say(c.cift_testleri(g, True, k))})
        t = pd.read_csv(OUT / f"3_ciftler_{g}_ortakli.csv")
        kalan = t[(t.q_egitim < .05) & (t.q_test < .05) & (t.oran_test < 1)].sort_values("oran_test")
        kalan.to_csv(OUT / f"3_kalan_{g}.csv", index=False, float_format="%.6f")
        iki = t[(t.q_egitim < .05) & (t.p_test < .05) & (t.oran_test < 1)].sort_values("oran_test")
        print(f"\n== {g}: q_egitim<.05 ve q_test<.05: {len(kalan)} | q_egitim<.05 ve p_test<.05: {len(iki)}")
        print(iki[["kaynak", "hedef", "q_egitim", "oran_test", "p_test", "q_test"]].round(4).to_string(index=False))
        print("testte q<.05 çiftlerin kaynağı:", t[(t.q_test < .05) & (t.oran_test < 1)].kaynak.value_counts().head(5).to_dict())
    p = pd.DataFrame(sat)
    p.to_csv(OUT / "3_plasebo_kaydirmalar.csv", index=False)
    print("\nPlasebo (ortak kontrollü), farklı kaydırmalar")
    print(p.groupby("girdi")[["egitim_p05", "egitim_q05", "bunlardan_testte_p05", "testte_q05"]].agg(["mean", "max"])
          .round(1).to_string())

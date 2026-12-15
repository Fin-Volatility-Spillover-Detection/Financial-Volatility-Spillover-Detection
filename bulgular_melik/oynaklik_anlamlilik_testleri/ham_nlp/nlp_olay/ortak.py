"""Olay veri tabanı için ortak tanımlar: gruplar, sektör adları, olay türleri, şema."""

from pathlib import Path

KLASOR = Path(__file__).resolve().parent
ISTEMLER = KLASOR / "istemler"
HAM = KLASOR / "ham_cevaplar"
VERI = KLASOR / "veri"
DOGRULAMA = KLASOR / "dogrulama"

# 28 Kasım'da elle kurulan 12 grup (bkz. bulgular_melik/12_plan_blok_graf.md). "Other" dışarıda.
GRUPLAR = {
    "temel_tuketim": ("Temel tüketim", ["Agric", "Food", "Soda", "Beer", "Smoke", "Hshld"]),
    "donemsel_tuketim": ("Tüketim (döngüsel)", ["Toys", "Fun", "Books", "Clths", "Txtls", "PerSv", "Rtail", "Meals", "Autos"]),
    "saglik": ("Sağlık", ["Hlth", "MedEq", "Drugs"]),
    "malzeme": ("Malzeme", ["Chems", "Rubbr", "Paper", "Boxes"]),
    "metal_madencilik": ("Metal/madencilik", ["Steel", "Gold", "Mines"]),
    "enerji": ("Enerji", ["Coal", "Oil"]),
    "altyapi": ("Altyapı (Util/Telcm)", ["Util", "Telcm"]),
    "sanayi": ("Sanayi", ["FabPr", "Mach", "ElcEq", "Aero", "Ships", "Guns"]),
    "insaat": ("İnşaat", ["BldMt", "Cnstr"]),
    "teknoloji": ("Teknoloji", ["Hardw", "Softw", "Chips", "LabEq", "BusSv"]),
    "tasima_toptan": ("Taşıma/toptan", ["Trans", "Whlsl"]),
    "finans": ("Finans", ["Banks", "Insur", "RlEst", "Fin"]),
}

# Fama–French 49 sektörünün İngilizce tanımları (French Data Library).
SEKTOR_ADI = {
    "Agric": "Agriculture", "Food": "Food Products", "Soda": "Candy & Soda",
    "Beer": "Beer & Liquor", "Smoke": "Tobacco Products", "Toys": "Recreation",
    "Fun": "Entertainment", "Books": "Printing and Publishing", "Hshld": "Consumer Goods",
    "Clths": "Apparel", "Hlth": "Healthcare (services)", "MedEq": "Medical Equipment",
    "Drugs": "Pharmaceutical Products", "Chems": "Chemicals", "Rubbr": "Rubber and Plastic Products",
    "Txtls": "Textiles", "BldMt": "Construction Materials", "Cnstr": "Construction",
    "Steel": "Steel Works", "FabPr": "Fabricated Products", "Mach": "Machinery",
    "ElcEq": "Electrical Equipment", "Autos": "Automobiles and Trucks", "Aero": "Aircraft",
    "Ships": "Shipbuilding, Railroad Equipment", "Guns": "Defense", "Gold": "Precious Metals",
    "Mines": "Non-Metallic and Industrial Metal Mining", "Coal": "Coal",
    "Oil": "Petroleum and Natural Gas", "Util": "Utilities", "Telcm": "Communication",
    "PerSv": "Personal Services", "BusSv": "Business Services", "Hardw": "Computers",
    "Softw": "Computer Software", "Chips": "Electronic Equipment",
    "LabEq": "Measuring and Control Equipment", "Paper": "Business Supplies",
    "Boxes": "Shipping Containers", "Trans": "Transportation", "Whlsl": "Wholesale",
    "Rtail": "Retail", "Meals": "Restaurants, Hotels, Motels", "Banks": "Banking",
    "Insur": "Insurance", "RlEst": "Real Estate", "Fin": "Trading",
}

TURLER = [
    "savas_jeopolitik",     # savaş, işgal, terör saldırısı, rejim değişimi
    "finansal_kriz",        # banka iflası, borç krizi, piyasa çöküşü, kurtarma
    "para_politikasi",      # merkez bankası kararları
    "ticaret_politikasi",   # gümrük vergisi, ihracat yasağı, ticaret anlaşması
    "duzenleme_hukuk",      # yasa, düzenleme, dava kararı
    "salgin",               # insan salgınları
    "hayvan_gida",          # hayvan hastalığı, gıda zehirlenmesi, gıda güvenliği
    "enerji_arzi",          # OPEC kararı, arz şoku
    "dogal_afet",           # kasırga, deprem, sel, kuraklık
    "kaza_felaket",         # endüstriyel kaza, sızıntı, uçak kazası
    "teknoloji",            # teknoloji şoku, siber olay
    "sirket_skandal_iflas", # sektörü sarsan şirket skandalı ya da iflası
    "emek_grev",            # büyük grev
    "rekabet_birlesme",     # sektöre büyük yeni rakip girişi, sektörü değiştiren birleşme
]

KAPSAMLAR = ["piyasa", "birkac_sektor", "tek_grup"]

# Ham cevaplardaki her olayın taşıması gereken alanlar.
ALANLAR = ["olay_id", "ad", "baslangic", "bitis", "tur", "kapsam", "sektorler", "kaynak_grup", "aciklama"]

BASLANGIC_MIN = "1985-01-01"
BASLANGIC_MAX = "2026-12-31"


def tum_sektorler():
    return [s for _, (_, ss) in GRUPLAR.items() for s in ss]


assert sorted(tum_sektorler()) == sorted(SEKTOR_ADI), "grup ve sektör listesi uyuşmuyor"

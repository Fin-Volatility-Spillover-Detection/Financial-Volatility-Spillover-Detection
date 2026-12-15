from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]


def _ayrim(bolum: dict, baslangic: str) -> dict:
    """train_son + baslangic → train: [baslangic, train_son]; val ve test olduğu gibi."""
    return {"train": [baslangic, bolum["train_son"]], "val": list(bolum["val"]), "test": list(bolum["test"])}


def load_config(path: str | Path = "configs/config.yaml") -> dict:
    """configs/config.yaml dosyasını okur. Göreli yollar repo köküne göre çözülür.

    Eğitim başlangıcı tek yerden (`baslangic`) gelir: cfg["split"]["train"] = [baslangic, train_son].
    Eğitimin 2015'te bittiği varyant cfg["split_2015"] altındadır (aynı biçim).
    """
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    with open(path, encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    for key, val in cfg["paths"].items():
        cfg["paths"][key] = ROOT / val
    cfg["split"] = _ayrim(cfg["split"], cfg["baslangic"])
    cfg["split_2015"] = _ayrim(cfg["split_2015"], cfg["baslangic"])
    return cfg

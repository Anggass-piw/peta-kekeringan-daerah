"""Gabungkan hasil SPI dengan geometri wilayah (GeoJSON)."""
import json
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def load_geojson(path=ROOT / "assets/indonesia_provinces.geojson"):
    return json.loads(Path(path).read_text())


def merge_spi_geo(spi_df, geo):
    name2cat = dict(zip(spi_df["province"], spi_df["category"]))
    name2spi = dict(zip(spi_df["province"], spi_df["spi3"]))
    features = []
    for f in geo["features"]:
        name = f["properties"]["name"]
        if name in name2cat:
            features.append({"type": "Feature", "properties": {**f["properties"], "spi3": name2spi[name], "category": name2cat[name]},
                             "geometry": f["geometry"]})
    return {"type": "FeatureCollection", "features": features}


if __name__ == "__main__":
    from spi_calculator import compute_spi
    geo = merge_spi_geo(compute_spi(), load_geojson())
    print("fitur tergabung:", len(geo["features"]))

"""Peta choropleth interaktif (Plotly) + server Flask."""
import json
import sys
from pathlib import Path
import plotly.express as px

sys.path.insert(0, str(Path(__file__).resolve().parent))
from spi_calculator import compute_spi, classify_spi
from geo_merge import load_geojson, merge_spi_geo

ROOT = Path(__file__).resolve().parents[1]


def build_figure():
    df = compute_spi()
    geo = merge_spi_geo(df, load_geojson())
    fig = px.choropleth(
        df, geojson=geo, locations="province", featureidkey="properties.name",
        color="spi3", hover_name="province", hover_data={"category": True, "spi3": ":.2f"},
        color_continuous_scale="RdYlBu", range_color=[-2.5, 2.5],
        title="Indeks Kekeringan (SPI-3) per Provinsi - kondisi terbaru")
    fig.update_geos(fitbounds="locations", visible=False)
    fig.update_layout(margin={"r": 0, "t": 50, "l": 0, "b": 0})
    return fig, df


def save_html(out=ROOT / "assets/kekeringan_spi.html"):
    fig, df = build_figure()
    fig.write_html(out, include_plotlyjs="cdn")
    return out, df


if __name__ == "__main__":
    if "--serve" in sys.argv:
        from flask import Flask, send_file
        app = Flask(__name__)

        @app.get("/")
        def index():
            return send_file(ROOT / "assets/kekeringan_spi.html")
        app.run(host="0.0.0.0", port=5000)
    else:
        out, df = save_html()
        print("peta interaktif:", out)
        print(df["category"].value_counts().to_string())

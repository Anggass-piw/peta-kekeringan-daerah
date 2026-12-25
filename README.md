# peta-kekeringan-daerah

Perhitungan SPI-3 per provinsi dari data curah hujan bulanan dan peta choropleth interaktif (Plotly + Flask).

## Struktur Proyek

```
peta-kekeringan-daerah/
├── .gitignore
├── README.md
├── requirements.txt
├── assets/
│   ├── indonesia_provinces.geojson
├── data/
│   ├── monthly_rainfall.csv
├── src/
│   ├── choropleth_app.py
│   ├── geo_merge.py
│   ├── spi_calculator.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/spi_calculator.py
python src/choropleth_app.py
python src/choropleth_app.py --serve  # server di http://localhost:5000
```

Peta interaktif tersimpan di `assets/kekeringan_spi.html`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

# peta-kekeringan-daerah

![Language](https://img.shields.io/badge/Language-HTML-E34F26?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Bencana%20%26%20Kebencanaan-F97316?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Perhitungan SPI-3 per provinsi dari data curah hujan bulanan dan peta choropleth interaktif (Plotly + Flask).

![Preview peta-kekeringan-daerah](assets/preview.png)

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

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).

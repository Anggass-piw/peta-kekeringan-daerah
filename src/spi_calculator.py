"""Perhitungan Standardized Precipitation Index (SPI) 3 bulan per wilayah."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import gamma

ROOT = Path(__file__).resolve().parents[1]


def spi_series(monthly_values, scale=3):
    """monthly_values: Series berurutan bulanan. SPI dihitung per bulan kalender."""
    from scipy.special import erfcinv
    s = pd.Series(monthly_values, dtype=float)
    acc = s.rolling(scale, min_periods=scale).sum()
    out = pd.Series(np.nan, index=s.index, dtype=float)
    months = s.index.month
    for m in range(1, 13):
        mask = np.asarray(months == m)
        vals = acc[mask].dropna()
        if len(vals) < 5:
            continue
        shape, loc, scale_p = gamma.fit(vals, floc=0)
        cdf = np.clip(gamma.cdf(acc[mask].to_numpy(), shape, loc=loc, scale=scale_p), 1e-4, 1 - 1e-4)
        out.iloc[np.where(mask)[0]] = -np.sqrt(2) * erfcinv(2 * cdf)
    return out


def classify_spi(x):
    if pd.isna(x):
        return "Tidak cukup data"
    if x <= -2.0:
        return "Kekeringan Ekstrem"
    if x <= -1.5:
        return "Kekeringan Berat"
    if x <= -1.0:
        return "Kekeringan Sedang"
    if x < 1.0:
        return "Normal"
    if x < 1.5:
        return "Agak Basah"
    if x < 2.0:
        return "Basah"
    return "Sangat Basah"



def compute_spi(path=ROOT / "data/monthly_rainfall.csv", scale=3):
    df = pd.read_csv(path)
    df["date"] = pd.to_datetime(dict(year=df["year"], month=df["month"], day=1))
    rows = []
    for province, g in df.groupby("province"):
        g = g.sort_values("date")
        spi = spi_series(g.set_index("date")["rainfall_mm"], scale)
        last = spi.dropna().iloc[-1] if spi.notna().any() else np.nan
        rows.append({"province": province, "date": g["date"].iloc[-1], "spi3": round(float(last), 3) if pd.notna(last) else np.nan,
                     "category": classify_spi(last)})
    return pd.DataFrame(rows)


if __name__ == "__main__":
    res = compute_spi()
    print(res.sort_values("spi3").head(8).to_string(index=False))

import pandas as pd
from pathlib import Path

dosya = next(Path("data").glob("*.csv"))
veri = pd.read_csv(dosya)

print("Veri seti boyutu:", veri.shape)

print("\nIlk 5 kayit:")
print(veri.head())

print("\nSutunlar ve veri tipleri:")
print(veri.dtypes)

print("\nEksik veri sayilari:")
print(veri.isnull().sum())

print("\nDoluluk orani istatistikleri:")
print(veri["Occupancy_Rate"].describe())

print("\nTarih araliklari:")
tarihler = pd.to_datetime(veri["Timestamp"]).sort_values()
print(tarihler.diff().value_counts().head())
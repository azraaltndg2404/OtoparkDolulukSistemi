import pandas as pd
import matplotlib.pyplot as plt
import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from veritabani_baglanti import baglanti_kur

# PostgreSQL verilerini cekme
baglanti = baglanti_kur()
cursor = baglanti.cursor()

cursor.execute("""
SELECT tarih_saat, doluluk_orani
FROM otopark_verileri
ORDER BY tarih_saat
""")

veri = pd.DataFrame(
    cursor.fetchall(),
    columns=["tarih_saat", "doluluk_orani"]
)

cursor.close()
baglanti.close()

# Gecmis doluluk oranlarini hazirlama
veri["gecmis_1"] = veri["doluluk_orani"].shift(1)
veri["gecmis_2"] = veri["doluluk_orani"].shift(2)
veri["gecmis_3"] = veri["doluluk_orani"].shift(3)

veri = veri.dropna()

X = veri[["gecmis_1", "gecmis_2", "gecmis_3"]]
y = veri["doluluk_orani"]

# Egitim ve test verilerini ayirma
ayrim = int(len(veri) * 0.8)

X_train = X.iloc[:ayrim]
X_test = X.iloc[ayrim:]
y_train = y.iloc[:ayrim]
y_test = y.iloc[ayrim:]

# Model egitimi
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Tahmin ve performans
tahmin = model.predict(X_test)

print("Model egitimi tamamlandi.")
print("MAE:", mean_absolute_error(y_test, tahmin))
print("R2:", r2_score(y_test, tahmin))
ortalama_tahmin = [y_train.mean()] * len(y_test)

print("Ortalama model MAE:",
      mean_absolute_error(y_test, ortalama_tahmin))
# Basit tahmin ile karsilastirma
print("Basit model MAE:",
      mean_absolute_error(y_test, X_test["gecmis_1"]))

# Modeli kaydetme
joblib.dump(model, "otopark_model.pkl")
print("Model kaydedildi.")

# Gercek ve tahmin edilen degerler
plt.figure(figsize=(12, 5))
plt.plot(y_test.to_numpy(), label="Gercek")
plt.plot(tahmin, label="Tahmin")
plt.title("Otopark Doluluk Tahmini")
plt.xlabel("Test Kayitlari")
plt.ylabel("Doluluk Orani")
plt.legend()
plt.tight_layout()
plt.savefig("tahmin_grafigi.png")
plt.show()

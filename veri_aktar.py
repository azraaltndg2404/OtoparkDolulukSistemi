import pandas as pd
from veritabani_baglanti import baglanti_kur

veri = pd.read_csv("data/IIoT_Smart_Parking_Management.csv")

baglanti = baglanti_kur()
cursor = baglanti.cursor()

sorgu = """
INSERT INTO otopark_verileri
(tarih_saat, park_yeri_id, doluluk_orani,
 doluluk_durumu, sicaklik, yagis,
 trafik_yogunlugu, otopark_bolgesi)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
"""

cursor.execute("SELECT COUNT(*) FROM otopark_verileri")

if cursor.fetchone()[0] == 0:
    for index, satir in veri.iterrows():
        cursor.execute(sorgu, (
            satir["Timestamp"],
            satir["Parking_Spot_ID"],
            satir["Occupancy_Rate"],
            satir["Occupancy_Status"],
            satir["Weather_Temperature"],
            satir["Weather_Precipitation"],
            satir["Nearby_Traffic_Level"],
            satir["Parking_Lot_Section"]
        ))

    baglanti.commit()
    print(len(veri), "kayit basariyla aktarildi.")
else:
    print("Tabloda zaten veri bulunuyor.")

cursor.close()
baglanti.close()

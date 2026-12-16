# Otopark Doluluk Tahmin Sistemi

## Projenin Amacı

Bu projenin amacı, geçmiş otopark doluluk verilerini
kullanarak makine öğrenmesi ile doluluk oranı tahmini
yapan bir sistem geliştirmektir.

## Kullanılan Teknolojiler

- Python
- PostgreSQL
- Docker
- Pandas
- Scikit-learn
- Matplotlib
- Flask
- HTML ve CSS
- REST API

## Veri Seti

Projede Kaggle üzerinden elde edilen
IIoT Smart Parking Management veri seti kullanılmıştır.
Veri setindeki 1000 kayıt PostgreSQL veritabanına
aktarılmıştır.

**Veri Seti Kaynağı:** [IIoT Smart Parking Management - Kaggle](https://www.kaggle.com/datasets/datasetengineer/smart-parking-management-dataset)

## Sistemin Çalışma Mantığı

1. Veri seti incelenir.
2. Veriler PostgreSQL veritabanına aktarılır.
3. Geçmiş üç doluluk oranı kullanılarak model eğitilir.
4. Gerçek ve tahmin edilen değerler grafikle karşılaştırılır.
5. Kullanıcı web arayüzünden doluluk değerlerini girer.
6. Sistem tahmini doluluk oranını hesaplar.
7. Tahmin sonuçları veritabanına kaydedilir.
8. REST API üzerinden de tahmin yapılabilir.

## Veritabanı Tabloları

- otopark_verileri
- tahmin_sonuclari

## Model Performansı

- MAE: 0.1426
- R2: -0.1162
- Ortalama model MAE: 0.1361
- Basit model MAE: 0.1884

Model, önceki değeri kullanan basit modele göre
daha düşük MAE elde etmiştir. Ancak ortalama
modelden daha başarılı olamamıştır.

Negatif R2 değeri modelin tahmin performansının
sınırlı olduğunu göstermektedir. Tahminler
deneysel olup kesin sonuç ifade etmemektedir.

## Kurulum ve Çalıştırma

1. Python ve Docker kurulmalıdır.
2. PostgreSQL veritabanı hazırlanmalıdır.
3. Veritabanı bağlantı ayarları düzenlenmelidir.
4. otopark_db.sql dosyası ile veritabanı yüklenebilir.
5. Gerekli kütüphaneler yüklenmelidir:

   pip install -r requirements.txt

6. Uygulama çalıştırılmalıdır:

   python app.py

7. Tarayıcıdan aşağıdaki adrese gidilmelidir:

   http://127.0.0.1:5001

## API

POST /api/tahmin

Örnek giriş:

{"gecmis_1":30,"gecmis_2":40,"gecmis_3":50}

Örnek çıktı:

{"tahmini_doluluk":37.25}

## Geliştirici

Azra Altundağ
Öğrenci No: 240411008
Biruni Üniversitesi
Yazılım Mühendisliği
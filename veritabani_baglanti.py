import psycopg2
from getpass import getpass

sifre = None

def baglanti_kur():
    global sifre

    if sifre is None:
        sifre = getpass("PostgreSQL sifresi: ")

    return psycopg2.connect(
        host="localhost",
        port=5432,
        database="otopark_db",
        user="postgres",
        password=sifre
    )

if __name__ == "__main__":
    try:
        baglanti = baglanti_kur()
        print("Veritabani baglantisi basarili!")
        baglanti.close()
    except psycopg2.Error as hata:
        print("Baglanti hatasi:", hata)
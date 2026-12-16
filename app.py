from flask import Flask, render_template, request, jsonify
import joblib
import pandas as pd
from veritabani_baglanti import baglanti_kur
import psycopg2
app = Flask(__name__)
model = joblib.load("otopark_model.pkl")

@app.route("/", methods=["GET", "POST"])
def ana_sayfa():
    sonuc = None

    if request.method == "POST":
        try:
            gecmis_1 = float(request.form["gecmis_1"])
            gecmis_2 = float(request.form["gecmis_2"])
            gecmis_3 = float(request.form["gecmis_3"])

            if all(0 <= x <= 100 for x in
                   [gecmis_1, gecmis_2, gecmis_3]):

                veri = pd.DataFrame({
                    "gecmis_1": [gecmis_1 / 100],
                    "gecmis_2": [gecmis_2 / 100],
                    "gecmis_3": [gecmis_3 / 100]
                })

                tahmin = model.predict(veri)[0]
                sonuc = round(tahmin * 100, 2)
                baglanti = baglanti_kur()
                cursor = baglanti.cursor()

                cursor.execute("""
                    INSERT INTO tahmin_sonuclari
                    (gecmis_1, gecmis_2, gecmis_3, tahmin)
                    VALUES (%s, %s, %s, %s)
                """, (gecmis_1 / 100, gecmis_2 / 100,
                      gecmis_3 / 100, float(tahmin)))

                baglanti.commit()
                cursor.close()
                baglanti.close()
            else:
                sonuc = "0 ile 100 arasinda deger giriniz."
        except (ValueError, KeyError):
            sonuc = "Gecerli bir deger giriniz."

    return render_template("index.html", sonuc=sonuc)
@app.route("/api/tahmin", methods=["POST"])
def api_tahmin():
    try:
        bilgi = request.get_json()

        g1 = float(bilgi["gecmis_1"])
        g2 = float(bilgi["gecmis_2"])
        g3 = float(bilgi["gecmis_3"])

        if not all(0 <= x <= 100 for x in [g1, g2, g3]):
            return jsonify({"hata": "Degerler 0-100 arasinda olmali"}), 400

        veri = pd.DataFrame({
            "gecmis_1": [g1 / 100],
            "gecmis_2": [g2 / 100],
            "gecmis_3": [g3 / 100]
        })

        tahmin = float(model.predict(veri)[0])

        baglanti = baglanti_kur()
        cursor = baglanti.cursor()

        cursor.execute("""
            INSERT INTO tahmin_sonuclari
            (gecmis_1, gecmis_2, gecmis_3, tahmin)
            VALUES (%s, %s, %s, %s)
        """, (g1 / 100, g2 / 100, g3 / 100, tahmin))

        baglanti.commit()
        cursor.close()
        baglanti.close()

        return jsonify({
            "tahmini_doluluk": round(tahmin * 100, 2)
        })

    except (ValueError, KeyError, TypeError):
        return jsonify({"hata": "Gecersiz veri"}), 400
if __name__ == "__main__":
    app.run(port=5001)
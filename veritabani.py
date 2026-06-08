import sqlite3

def veritabani_olustur():
    baglanti = sqlite3.connect("oyun_kayit.db")
    imlec = baglanti.cursor()
    imlec.execute("CREATE TABLE IF NOT EXISTS skorlar (isim TEXT, skor INTEGER)")
    baglanti.commit()
    baglanti.close()

def skor_kaydet(isim, skor):
    baglanti = sqlite3.connect("oyun_kayit.db")
    imlec = baglanti.cursor()
    imlec.execute("INSERT INTO skorlar (isim, skor) VALUES (?, ?)", (isim, skor))
    baglanti.commit()
    baglanti.close()

def skorlari_getir():
    try:
        baglanti = sqlite3.connect("oyun_kayit.db")
        imlec = baglanti.cursor()
        imlec.execute("SELECT isim, skor FROM skorlar ORDER BY skor DESC LIMIT 5")
        liste = imlec.fetchall()
        baglanti.close()
        return liste
    except:
        return []
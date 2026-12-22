from database.connection import veritabani_baglantisi


# MÜŞTERİLERİ GETİRME
def musterileri_getir():
    baglanti = veritabani_baglantisi()

    if baglanti is None:
        return None

    try:
        cursor = baglanti.cursor()

        cursor.execute("""
            SELECT musteri_id, ad, soyad, telefon, email, adres
            FROM Musteri
            ORDER BY musteri_id
        """)

        musteriler = cursor.fetchall()
        return musteriler

    except Exception as hata:
        print("Müşteriler getirilirken hata:", hata)
        return None

    finally:
        baglanti.close()


# MÜŞTERİ EKLEME
def musteri_ekle(ad, soyad, telefon, email, adres):
    baglanti = veritabani_baglantisi()

    if baglanti is None:
        return False

    try:
        cursor = baglanti.cursor()

        cursor.execute("""
            INSERT INTO Musteri (ad, soyad, telefon, email, adres)
            VALUES (?, ?, ?, ?, ?)
        """, (ad, soyad, telefon, email, adres))

        baglanti.commit()
        return True

    except Exception as hata:
        print("Müşteri ekleme hatası:", hata)
        baglanti.rollback()
        return False

    finally:
        baglanti.close()


# MÜŞTERİ SİLME
def musteri_sil(musteri_id):
    baglanti = veritabani_baglantisi()

    if baglanti is None:
        return False

    try:
        cursor = baglanti.cursor()

        cursor.execute("""
            DELETE FROM Musteri
            WHERE musteri_id = ?
        """, (musteri_id,))

        if cursor.rowcount == 0:
            baglanti.rollback()
            return False

        baglanti.commit()
        return True

    except Exception as hata:
        print("Müşteri silme hatası:", hata)
        baglanti.rollback()
        return False

    finally:
        baglanti.close()

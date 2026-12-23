
from database.connection import veritabani_baglantisi


def guzergahlari_getir():
    connection = veritabani_baglantisi()

    if connection is None:
        return []

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                guzergah_id,
                guzergah_adi,
                baslangic_noktasi,
                bitis_noktasi,
                gonderi_id
            FROM Guzergah
        """)

        return cursor.fetchall()

    except Exception as hata:
        print("Guzergah listeleme hatasi:", hata)
        return []

    finally:
        connection.close()


def guzergah_ekle(ad, baslangic, bitis, gonderi_id):
    connection = veritabani_baglantisi()

    if connection is None:
        return False

    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO Guzergah (
                guzergah_adi,
                baslangic_noktasi,
                bitis_noktasi,
                gonderi_id
            )
            VALUES (?, ?, ?, ?)
        """, (ad, baslangic, bitis, gonderi_id))

        connection.commit()
        return True

    except Exception as hata:
        connection.rollback()
        print("Guzergah ekleme hatasi:", hata)
        return False

    finally:
        connection.close()


def duraklari_getir(guzergah_id):
    connection = veritabani_baglantisi()

    if connection is None:
        return []

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                durak_id,
                durak_adi,
                durak_adresi,
                guzergah_id
            FROM Durak
            WHERE guzergah_id = ?
        """, (guzergah_id,))

        return cursor.fetchall()

    except Exception as hata:
        print("Durak listeleme hatasi:", hata)
        return []

    finally:
        connection.close()


def durak_ekle(ad, adres, guzergah_id):
    connection = veritabani_baglantisi()

    if connection is None:
        return False

    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO Durak (
                durak_adi,
                durak_adresi,
                guzergah_id
            )
            VALUES (?, ?, ?)
        """, (ad, adres, guzergah_id))

        connection.commit()
        return True

    except Exception as hata:
        connection.rollback()
        print("Durak ekleme hatasi:", hata)
        return False

    finally:
        connection.close()


from database.connection import veritabani_baglantisi


def kuryeleri_getir():
    connection = veritabani_baglantisi()
    if connection is None:
        return []

    try:
        cursor = connection.cursor()
        cursor.execute("""
            SELECT
                k.kurye_id,
                k.ad,
                k.soyad,
                k.telefon,
                k.sube_id,
                k.arac_id
            FROM Kurye k
        """)
        return cursor.fetchall()
    except Exception as hata:
        print("Kurye listeleme hatasi:", hata)
        return []
    finally:
        connection.close()


def kurye_ekle(ad, soyad, telefon, sube_id, arac_id):
    connection = veritabani_baglantisi()
    if connection is None:
        return False

    try:
        cursor = connection.cursor()
        cursor.execute("""
            INSERT INTO Kurye (ad, soyad, telefon, sube_id, arac_id)
            VALUES (?, ?, ?, ?, ?)
        """, (ad, soyad, telefon, sube_id, arac_id))

        connection.commit()
        return True

    except Exception as hata:
        connection.rollback()
        print("Kurye ekleme hatasi:", hata)
        return False
    finally:
        connection.close()


def kurye_sil(kurye_id):
    connection = veritabani_baglantisi()
    if connection is None:
        return False

    try:
        cursor = connection.cursor()
        cursor.execute(
            "DELETE FROM Kurye WHERE kurye_id = ?",
            (kurye_id,)
        )
        connection.commit()
        return cursor.rowcount > 0

    except Exception as hata:
        connection.rollback()
        print("Kurye silme hatasi:", hata)
        return False
    finally:
        connection.close()


def kurye_guncelle(kurye_id, ad, soyad, telefon, sube_id, arac_id):
    connection = veritabani_baglantisi()
    if connection is None:
        return False

    try:
        cursor = connection.cursor()
        cursor.execute("""
            UPDATE Kurye
            SET ad = ?,
                soyad = ?,
                telefon = ?,
                sube_id = ?,
                arac_id = ?
            WHERE kurye_id = ?
        """, (ad, soyad, telefon, sube_id, arac_id, kurye_id))

        connection.commit()
        return cursor.rowcount > 0

    except Exception as hata:
        connection.rollback()
        print("Kurye guncelleme hatasi:", hata)
        return False
    finally:
        connection.close()

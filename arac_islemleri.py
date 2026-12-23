
from database.connection import veritabani_baglantisi


def araclari_getir():
    connection = veritabani_baglantisi()
    if connection is None:
        return []

    try:
        cursor = connection.cursor()
        cursor.execute("""
            SELECT arac_id, plaka, durum
            FROM Arac
        """)
        return cursor.fetchall()

    except Exception as hata:
        print("Arac listeleme hatasi:", hata)
        return []
    finally:
        connection.close()


def arac_ekle(plaka, durum):
    connection = veritabani_baglantisi()
    if connection is None:
        return False

    try:
        cursor = connection.cursor()
        cursor.execute("""
            INSERT INTO Arac (plaka, durum)
            VALUES (?, ?)
        """, (plaka, durum))

        connection.commit()
        return True

    except Exception as hata:
        connection.rollback()
        print("Arac ekleme hatasi:", hata)
        return False
    finally:
        connection.close()


def arac_sil(arac_id):
    connection = veritabani_baglantisi()
    if connection is None:
        return False

    try:
        cursor = connection.cursor()
        cursor.execute(
            "DELETE FROM Arac WHERE arac_id = ?",
            (arac_id,)
        )

        connection.commit()
        return cursor.rowcount > 0

    except Exception as hata:
        connection.rollback()
        print("Arac silme hatasi:", hata)
        return False
    finally:
        connection.close()


def arac_guncelle(arac_id, plaka, durum):
    connection = veritabani_baglantisi()
    if connection is None:
        return False

    try:
        cursor = connection.cursor()
        cursor.execute("""
            UPDATE Arac
            SET plaka = ?, durum = ?
            WHERE arac_id = ?
        """, (plaka, durum, arac_id))

        connection.commit()
        return cursor.rowcount > 0

    except Exception as hata:
        connection.rollback()
        print("Arac guncelleme hatasi:", hata)
        return False
    finally:
        connection.close()

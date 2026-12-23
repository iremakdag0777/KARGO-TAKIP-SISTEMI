
from database.connection import veritabani_baglantisi


def kargo_sorgula(takip_no):
    connection = veritabani_baglantisi()
    if connection is None:
        return None, []

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                g.gonderi_id,
                g.takip_no,
                g.gonderim_tarihi,
                g.gonderi_durum,
                g.teslimat_adresi,
                g.agirlik
            FROM Gonderi g
            WHERE g.takip_no = ?
        """, (takip_no,))

        gonderi = cursor.fetchone()

        if gonderi is None:
            return None, []

        cursor.execute("""
            SELECT takip_id, tarih_saat, aciklama
            FROM TakipOlayi
            WHERE gonderi_id = ?
            ORDER BY tarih_saat DESC
        """, (gonderi.gonderi_id,))

        olaylar = cursor.fetchall()

        return gonderi, olaylar

    except Exception as hata:
        print("Kargo sorgulama hatasi:", hata)
        return None, []

    finally:
        connection.close()


def takip_olayi_ekle(takip_no, aciklama, yeni_durum=None):
    connection = veritabani_baglantisi()
    if connection is None:
        return False

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT gonderi_id
            FROM Gonderi
            WHERE takip_no = ?
        """, (takip_no,))

        sonuc = cursor.fetchone()

        if sonuc is None:
            return False

        gonderi_id = sonuc[0]

        cursor.execute("""
            INSERT INTO TakipOlayi
                (tarih_saat, aciklama, gonderi_id)
            VALUES (GETDATE(), ?, ?)
        """, (aciklama, gonderi_id))

        if yeni_durum:
            cursor.execute("""
                UPDATE Gonderi
                SET gonderi_durum = ?
                WHERE gonderi_id = ?
            """, (yeni_durum, gonderi_id))

        connection.commit()
        return True

    except Exception as hata:
        connection.rollback()
        print("Takip olayi ekleme hatasi:", hata)
        return False

    finally:
        connection.close()

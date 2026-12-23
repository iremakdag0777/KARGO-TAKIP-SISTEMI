
from database.connection import veritabani_baglantisi


def gonderileri_getir():
    connection = veritabani_baglantisi()

    if connection is None:
        return []

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                gonderi_id,
                takip_no,
                gonderim_tarihi,
                agirlik,
                teslimat_adresi,
                gonderi_durum,
                musteri_id,
                cikis_sube_id,
                varis_sube_id,
                tarife_id,
                kurye_id
            FROM Gonderi
        """)

        return cursor.fetchall()

    except Exception as hata:
        print("Gonderiler getirilirken hata:", hata)
        return []

    finally:
        connection.close()


def gonderi_ekle(takip_no, gonderim_tarihi, agirlik,
                 teslimat_adresi, gonderi_durum,
                 musteri_id, cikis_sube_id,
                 varis_sube_id, tarife_id, kurye_id):

    connection = veritabani_baglantisi()

    if connection is None:
        return False

    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO Gonderi (
                takip_no,
                gonderim_tarihi,
                agirlik,
                teslimat_adresi,
                gonderi_durum,
                musteri_id,
                cikis_sube_id,
                varis_sube_id,
                tarife_id,
                kurye_id
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            takip_no,
            gonderim_tarihi,
            agirlik,
            teslimat_adresi,
            gonderi_durum,
            musteri_id,
            cikis_sube_id,
            varis_sube_id,
            tarife_id,
            kurye_id
        ))

        connection.commit()
        return True

    except Exception as hata:
        connection.rollback()
        print("Gonderi ekleme hatasi:", hata)
        return False

    finally:
        connection.close()


def gonderi_sil(gonderi_id):
    connection = veritabani_baglantisi()

    if connection is None:
        return False

    try:
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM Gonderi WHERE gonderi_id = ?",
            (gonderi_id,)
        )

        connection.commit()
        return cursor.rowcount > 0

    except Exception as hata:
        connection.rollback()
        print("Gonderi silme hatasi:", hata)
        return False

    finally:
        connection.close()

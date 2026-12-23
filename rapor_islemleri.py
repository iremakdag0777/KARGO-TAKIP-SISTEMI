
from database.connection import veritabani_baglantisi


def genel_rapor_getir():
    connection = veritabani_baglantisi()
    if connection is None:
        return None

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                COUNT(*) AS toplam_gonderi,
                SUM(CASE
                    WHEN gonderi_durum = N'Teslim Edildi'
                    THEN 1 ELSE 0
                END) AS teslim_edilen,
                SUM(CASE
                    WHEN gonderi_durum = N'Beklemede'
                    THEN 1 ELSE 0
                END) AS bekleyen,
                SUM(CASE
                    WHEN gonderi_durum = N'Yolda'
                    THEN 1 ELSE 0
                END) AS yolda
            FROM Gonderi
        """)

        sonuc = cursor.fetchone()

        return {
            "toplam": sonuc[0] or 0,
            "teslim_edilen": sonuc[1] or 0,
            "bekleyen": sonuc[2] or 0,
            "yolda": sonuc[3] or 0
        }

    except Exception as hata:
        print("Rapor getirme hatasi:", hata)
        return None

    finally:
        connection.close()


def kurye_raporu_getir():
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
                COUNT(g.gonderi_id) AS toplam_gonderi
            FROM Kurye k
            LEFT JOIN Gonderi g
                ON k.kurye_id = g.kurye_id
            GROUP BY
                k.kurye_id,
                k.ad,
                k.soyad
            ORDER BY toplam_gonderi DESC
        """)

        return cursor.fetchall()

    except Exception as hata:
        print("Kurye raporu hatasi:", hata)
        return []

    finally:
        connection.close()


def durum_raporu_getir():
    connection = veritabani_baglantisi()
    if connection is None:
        return []

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                gonderi_durum,
                COUNT(*) AS toplam
            FROM Gonderi
            GROUP BY gonderi_durum
        """)

        return cursor.fetchall()

    except Exception as hata:
        print("Durum raporu hatasi:", hata)
        return []

    finally:
        connection.close()

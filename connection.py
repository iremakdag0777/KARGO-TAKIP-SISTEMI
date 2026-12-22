
import pyodbc


def veritabani_baglantisi():
    try:
        connection = pyodbc.connect(
            "DRIVER={ODBC Driver 17 for SQL Server};"
            "SERVER=localhost;"
            "DATABASE=kargo_takip_sistemi;"
            "Trusted_Connection=yes;"
        )

        print("Veritabanı bağlantısı başarılı!")
        return connection

    except Exception as hata:
        print("Veritabanı bağlantı hatası:", hata)
        return None

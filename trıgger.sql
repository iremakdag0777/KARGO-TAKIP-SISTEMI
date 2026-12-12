
USE kargo_takip_sistemi;
GO

/* 1. Gönderi durum geçmişi tablosu */

IF OBJECT_ID('GonderiDurumGecmisi', 'U') IS NULL
BEGIN
    CREATE TABLE GonderiDurumGecmisi (
        gecmis_id INT IDENTITY(1,1) PRIMARY KEY,
        gonderi_id INT NOT NULL,
        eski_durum VARCHAR(50),
        yeni_durum VARCHAR(50),
        degisiklik_tarihi DATETIME DEFAULT GETDATE()
    );
END;
GO


/*  2. Gönderi durum değişikliği Trigger'ı */

CREATE OR ALTER TRIGGER trg_GonderiDurumDegisikligi
ON Gonderi
AFTER UPDATE
AS
BEGIN
    SET NOCOUNT ON;

    INSERT INTO GonderiDurumGecmisi
    (
        gonderi_id,
        eski_durum,
        yeni_durum,
        degisiklik_tarihi
    )
    SELECT
        D.gonderi_id,
        D.gonderi_durum,
        I.gonderi_durum,
        GETDATE()
    FROM deleted D
    INNER JOIN inserted I
        ON D.gonderi_id = I.gonderi_id
    WHERE
        ISNULL(D.gonderi_durum, '') <>
        ISNULL(I.gonderi_durum, '');
END;
GO


SELECT *
FROM GonderiDurumGecmisi;
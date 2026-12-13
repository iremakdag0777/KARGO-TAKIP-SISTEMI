
USE kargo_takip_sistemi;
GO

/* 1. Gönderi ücretini hesaplayan fonksiyon */

CREATE OR ALTER FUNCTION dbo.fn_UcretHesapla
(
    @agirlik DECIMAL(10,2)
)
RETURNS DECIMAL(10,2)
AS
BEGIN
    DECLARE @ucret DECIMAL(10,2);

    SELECT TOP (1)
        @ucret = fiyat
    FROM UcretTarifesi
    WHERE @agirlik BETWEEN min_agirlik AND max_agirlik
    ORDER BY min_agirlik DESC;

    RETURN @ucret;
END;
GO


/* 2. Gönderinin durumunu getiren fonksiyon */

CREATE OR ALTER FUNCTION dbo.fn_GonderiDurumu
(
    @gonderi_id INT
)
RETURNS VARCHAR(50)
AS
BEGIN
    DECLARE @durum VARCHAR(50);

    SELECT @durum = gonderi_durum
    FROM Gonderi
    WHERE gonderi_id = @gonderi_id;

    RETURN @durum;
END;
GO


/* Gönderilerin ücretlerini hesaplama*/

SELECT
    gonderi_id,
    agirlik,
    dbo.fn_UcretHesapla(agirlik) AS HesaplananUcret
FROM Gonderi;
GO

/* Gönderilerin mevcut durumlarını görüntüleme */
SELECT
    gonderi_id,
    dbo.fn_GonderiDurumu(gonderi_id) AS GonderiDurumu
FROM Gonderi;
GO
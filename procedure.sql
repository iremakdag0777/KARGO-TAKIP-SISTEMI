
USE kargo_takip_sistemi;
GO

/* 1. Müşterinin gönderilerini listeleme */

CREATE OR ALTER PROCEDURE sp_MusteriGonderileri
    @musteri_id INT
AS
BEGIN
    SELECT *
    FROM Gonderi
    WHERE musteri_id = @musteri_id;
END;
GO


/* 2. Şubedeki kuryeleri listeleme */

CREATE OR ALTER PROCEDURE sp_SubeKuryeleri
    @sube_id INT
AS
BEGIN
    SELECT *
    FROM Kurye
    WHERE sube_id = @sube_id;
END;
GO


/* 3. Ücret tarifelerini listeleme */

CREATE OR ALTER PROCEDURE sp_UcretTarifeleri
AS
BEGIN
    SELECT *
    FROM UcretTarifesi;
END;
GO


-- 1. Müşteri numarası 1 olan müşterinin gönderileri
EXEC sp_MusteriGonderileri @musteri_id = 1;
GO

-- 2. Şube numarası 1 olan şubenin kuryeleri
EXEC sp_SubeKuryeleri @sube_id = 1;
GO

-- 3. Bütün ücret tarifeleri
EXEC sp_UcretTarifeleri;
GO
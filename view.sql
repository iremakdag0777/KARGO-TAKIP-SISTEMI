
USE kargo_takip_sistemi;
GO

/* 1. Müşteri ve gönderi bilgileri*/

CREATE OR ALTER VIEW vw_MusteriGonderileri
AS
SELECT
    M.musteri_id,
    M.ad,
    M.soyad,
    G.gonderi_id
FROM Musteri M
INNER JOIN Gonderi G
ON M.musteri_id = G.musteri_id;
GO


/* 2. Şubelere göre kurye sayıları */

CREATE OR ALTER VIEW vw_SubeKuryeSayilari
AS
SELECT
    sube_id,
    COUNT(*) AS KuryeSayisi
FROM Kurye
GROUP BY sube_id;
GO


/* 3. Ücret tarifeleri görünümü */

CREATE OR ALTER VIEW vw_UcretTarifeleri
AS
SELECT
    min_agirlik,
    max_agirlik,
    fiyat
FROM UcretTarifesi;
GO

SELECT * FROM vw_MusteriGonderileri;
GO

SELECT * FROM vw_SubeKuryeSayilari;
GO

SELECT * FROM vw_UcretTarifeleri;
GO
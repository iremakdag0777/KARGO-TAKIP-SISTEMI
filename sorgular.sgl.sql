
USE kargo_takip_sistemi;
GO


-- 1. Tüm müşterileri listeleme
SELECT * FROM Musteri;
GO

-- 2. Tüm kuryeleri listeleme
SELECT * FROM Kurye;
GO

-- 3. Tüm araçları listeleme
SELECT * FROM Arac;
GO

-- 4. Tüm şubeleri listeleme
SELECT * FROM Sube;
GO

-- 5. Adı Burak olan müşteriler
SELECT *
FROM Musteri
WHERE ad = 'Burak';
GO

-- 6. Birinci şubedeki kuryeler
SELECT *
FROM Kurye
WHERE sube_id = 1;
GO

-- 7. Minimum ağırlığı 5'ten büyük tarifeler
SELECT *
FROM UcretTarifesi
WHERE min_agirlik > 5;
GO

-- 8. Müşterileri ada göre sıralama
SELECT *
FROM Musteri
ORDER BY ad ASC;
GO

-- 9. Adı Burak ve soyadı Çam olan müşteri
SELECT *
FROM Musteri
WHERE ad = 'Burak' AND soyad = 'Çam';
GO

-- 10. Adı Burak veya Mehmet olan müşteriler
SELECT *
FROM Musteri
WHERE ad = 'Burak' OR ad = 'Mehmet';
GO

-- 11. Adı B harfiyle başlayan müşteriler
SELECT *
FROM Musteri
WHERE ad LIKE 'B%';
GO

-- 12. Minimum ağırlığı 1 ile 10 arasında olan tarifeler
SELECT *
FROM UcretTarifesi
WHERE min_agirlik BETWEEN 1 AND 10;
GO


-- 13. Müşteriler ve gönderileri
SELECT M.*, G.*
FROM Musteri M
INNER JOIN Gonderi G
ON M.musteri_id = G.musteri_id;
GO

-- 14. Gönderisi olsun veya olmasın tüm müşteriler
SELECT M.*, G.*
FROM Musteri M
LEFT JOIN Gonderi G
ON M.musteri_id = G.musteri_id;
GO

-- 15. Kuryeler ve bağlı oldukları şubeler
SELECT K.kurye_id, K.sube_id
FROM Kurye K
INNER JOIN Sube S
ON K.sube_id = S.sube_id;
GO

-- 16. Tüm gönderiler ve varsa müşteri bilgileri
SELECT M.*, G.*
FROM Musteri M
RIGHT JOIN Gonderi G
ON M.musteri_id = G.musteri_id;
GO

-- 17. Müşteri, gönderi ve güzergah bilgileri
SELECT M.*, G.*, Z.*
FROM Musteri M
INNER JOIN Gonderi G
ON M.musteri_id = G.musteri_id
INNER JOIN Guzergah Z
ON G.gonderi_id = Z.gonderi_id;
GO

-- 18. Tekrarsız şube numaraları
SELECT DISTINCT sube_id
FROM Kurye;
GO

-- 19. Şubelere göre kurye sayıları
SELECT sube_id, COUNT(*) AS KuryeSayisi
FROM Kurye
GROUP BY sube_id;
GO

-- 20. Ücret tarifelerinin toplam fiyatı
SELECT SUM(fiyat) AS ToplamFiyat
FROM UcretTarifesi;
GO

-- 21. Ortalama tarife fiyatı
SELECT AVG(fiyat) AS OrtalamaFiyat
FROM UcretTarifesi;
GO

-- 22. İkiden fazla kuryesi olan şubeler
SELECT sube_id, COUNT(*) AS KuryeSayisi
FROM Kurye
GROUP BY sube_id
HAVING COUNT(*) > 2;
GO

-- 23. Şubelerdeki kurye sayılarını büyükten küçüğe sıralama
SELECT sube_id, COUNT(*) AS KuryeSayisi
FROM Kurye
GROUP BY sube_id
ORDER BY KuryeSayisi DESC;
GO

-- 24. Ortalama fiyattan yüksek tarifeler
SELECT *
FROM UcretTarifesi
WHERE fiyat > (
    SELECT AVG(fiyat)
    FROM UcretTarifesi
);
GO

-- 25. Birinci ve ikinci şubedeki kuryeler
SELECT *
FROM Kurye
WHERE sube_id IN (1, 2);
GO

-- 26. Birinci ve ikinci şube dışındaki kuryeler
SELECT *
FROM Kurye
WHERE sube_id NOT IN (1, 2);
GO

-- 27. En az bir gönderisi olan müşteriler
SELECT *
FROM Musteri M
WHERE EXISTS (
    SELECT 1
    FROM Gonderi G
    WHERE G.musteri_id = M.musteri_id
);
GO

-- 28. Hiç gönderisi olmayan müşteriler
SELECT *
FROM Musteri M
WHERE NOT EXISTS (
    SELECT 1
    FROM Gonderi G
    WHERE G.musteri_id = M.musteri_id
);
GO


-- 29. Şubelerin kurye sayılarını CTE ile sıralama
WITH SubeKurye AS (
    SELECT sube_id, COUNT(*) AS KuryeSayisi
    FROM Kurye
    GROUP BY sube_id
)
SELECT *
FROM SubeKurye
ORDER BY KuryeSayisi DESC;
GO

-- 30. Tarifeleri fiyatlarına göre sınıflandırma
SELECT fiyat,
    CASE
        WHEN fiyat < 100 THEN 'Ucuz'
        WHEN fiyat BETWEEN 100 AND 500 THEN 'Orta'
        ELSE 'Pahali'
    END AS FiyatDurumu
FROM UcretTarifesi;
GO

-- 31. Kuryeleri şube numarasına göre etiketleme
SELECT kurye_id, sube_id,
    CASE
        WHEN sube_id = 1 THEN 'Sube 1'
        WHEN sube_id = 2 THEN 'Sube 2'
        ELSE 'Diger Subeler'
    END AS SubeBilgisi
FROM Kurye;
GO

-- 32. Kurye ve şube tablolarındaki şube numaralarını birleştirme
SELECT sube_id
FROM Kurye
UNION
SELECT sube_id
FROM Sube;
GO

USE TraceabilityDB;
GO

-- 2. tablolar
CREATE TABLE EtGiris (
  id INT IDENTITY(1,1) PRIMARY KEY,
  hayvan_kodu NVARCHAR(50) NOT NULL,
  tedarikci NVARCHAR(100) NULL,
  giris_tarihi DATE NOT NULL,
  parti_no NVARCHAR(50) NOT NULL
);

CREATE TABLE Uretim (
  id INT IDENTITY(1,1) PRIMARY KEY,
  urun_adi NVARCHAR(100) NOT NULL,
  urun_parti_no NVARCHAR(50) NOT NULL,
  kullanilan_hayvan_parti_no NVARCHAR(50) NULL,
  uretim_tarihi DATE NOT NULL,
  skt DATE NULL
);

CREATE TABLE Sevkiyat (
  id INT IDENTITY(1,1) PRIMARY KEY,
  urun_parti_no NVARCHAR(50) NOT NULL,
  bayi NVARCHAR(100) NOT NULL,
  cikis_tarihi DATE NOT NULL,
  miktar INT NOT NULL
);

-- indeksler (sorgu hýzlandýrma)
CREATE INDEX IX_Uretim_UrunParti ON Uretim (urun_parti_no);
CREATE INDEX IX_EtGiris_PartiNo ON EtGiris (parti_no);
CREATE INDEX IX_Sevkiyat_UrunParti ON Sevkiyat (urun_parti_no);
GO


-- Et giriþ kayýtlarý
INSERT INTO EtGiris(hayvan_kodu, tedarikci, giris_tarihi, parti_no)
VALUES 
 ('H001','Anadolu Çiftliði','2025-09-01','P001'),
 ('H002','Marmara Çiftliði','2025-09-02','P002'),
 ('H003','Ege Çiftliði','2025-09-03','P003'),
 ('H004','Karadeniz Çiftliði','2025-09-04','P004'),
 ('H005','Doðu Çiftliði','2025-09-05','P005');

-- Üretim kayýtlarý
INSERT INTO Uretim(urun_adi, urun_parti_no, kullanilan_hayvan_parti_no, uretim_tarihi, skt)
VALUES
 ('Dana Sucuk','U001','P001','2025-09-06','2025-10-06'),
 ('Kuzu Kavurma','U002','P002','2025-09-07','2025-10-07'),
 ('Tavuk Nugget','U003','P003','2025-09-08','2025-09-28'),
 ('Hindi Salam','U004','P004','2025-09-09','2025-10-09'),
 ('Dana Pastýrma','U005','P005','2025-09-10','2025-10-25');

-- Sevkiyat kayýtlarý
INSERT INTO Sevkiyat(urun_parti_no, bayi, cikis_tarihi, miktar)
VALUES
 ('U001','Migros','2025-09-07',120),
 ('U001','CarrefourSA','2025-09-08',80),
 ('U002','Þok','2025-09-09',150),
 ('U003','Bim','2025-09-10',200),
 ('U004','A101','2025-09-11',130),
 ('U005','Metro','2025-09-12',90);

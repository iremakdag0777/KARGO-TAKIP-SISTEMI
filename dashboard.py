from datetime import datetime
import sys

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QGridLayout,
    QLabel,
    QFrame,
    QPushButton,
    QStackedWidget,
    QLineEdit,
    QTableWidget,
    QTableWidgetItem,
    QMessageBox,
    QAbstractItemView,
    QComboBox,
    QHeaderView
)
from PySide6.QtCore import Qt

from database.musteri_islemleri import (
    musterileri_getir,
    musteri_ekle as db_musteri_ekle,
    musteri_sil as db_musteri_sil
)

from database.gonderi_islemleri import (
    gonderileri_getir,
    gonderi_ekle as db_gonderi_ekle,
    gonderi_sil as db_gonderi_sil
)

from database.kurye_islemleri import (
    kuryeleri_getir,
    kurye_ekle as db_kurye_ekle,
    kurye_sil as db_kurye_sil
)

from database.arac_islemleri import (
    araclari_getir,
    arac_ekle as db_arac_ekle,
    arac_sil as db_arac_sil
)

from database.takip_islemleri import (
    kargo_sorgula as db_kargo_sorgula
)

from database.rapor_islemleri import (
    genel_rapor_getir,
    durum_raporu_getir
)


class Dashboard(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Kargo Takip Sistemi")
        self.resize(1200, 750)

        self.arayuzu_olustur()

        self.ana_istatistikleri_guncelle()
        self.raporlari_guncelle()

    # ANA ARAYÜZ

    def arayuzu_olustur(self):

        ana_layout = QHBoxLayout(self)
        ana_layout.setContentsMargins(0, 0, 0, 0)
        ana_layout.setSpacing(0)

        sol_menu = QFrame()
        sol_menu.setFixedWidth(230)

        sol_menu.setStyleSheet("""
            QFrame {
                background-color: #17243A;
            }
        """)

        menu_layout = QVBoxLayout(sol_menu)

        logo = QLabel("KARGO TAKİP")
        logo.setStyleSheet("""
            color: white;
            font-size: 22px;
            font-weight: bold;
            padding: 20px;
        """)

        menu_layout.addWidget(logo)

        self.sayfalar = QStackedWidget()

        self.ana_sayfa_olustur()
        self.musteriler_sayfasi_olustur()
        self.gonderiler_sayfasi_olustur()
        self.kargo_takip_sayfasi_olustur()
        self.kuryeler_sayfasi_olustur()
        self.araclar_sayfasi_olustur()
        self.raporlar_sayfasi_olustur()

        sayfa_isimleri = [
            "Ana Sayfa",
            "Müşteriler",
            "Gönderiler",
            "Kargo Takip",
            "Kuryeler",
            "Araçlar",
            "Raporlar"
        ]

        for index, isim in enumerate(sayfa_isimleri):

            buton = QPushButton(isim)
            buton.setFixedHeight(45)

            buton.setStyleSheet("""
                QPushButton {
                    color: white;
                    background-color: transparent;
                    border: none;
                    text-align: left;
                    padding-left: 25px;
                    font-size: 14px;
                }

                QPushButton:hover {
                    background-color: #293B55;
                }
            """)

            buton.clicked.connect(
                lambda checked=False, i=index:
                self.sayfa_degistir(i)
            )

            menu_layout.addWidget(buton)

        menu_layout.addStretch()

        ana_layout.addWidget(sol_menu)
        ana_layout.addWidget(self.sayfalar)

    # ORTAK BAŞLIK

    def baslik_olustur(self, baslik_metni, aciklama_metni, layout):

        baslik = QLabel(baslik_metni)
        baslik.setStyleSheet("""
            color: #17243A;
            font-size: 26px;
            font-weight: bold;
        """)

        aciklama = QLabel(aciklama_metni)
        aciklama.setStyleSheet("""
            color: #666666;
            font-size: 14px;
        """)

        layout.addWidget(baslik)
        layout.addWidget(aciklama)

    # ORTAK TABLO AYARLARI

    def tablo_ayarla(self, tablo, sutun_sayisi, basliklar):

        tablo.setColumnCount(sutun_sayisi)
        tablo.setHorizontalHeaderLabels(basliklar)

        tablo.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        tablo.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )

        tablo.setSelectionMode(
            QAbstractItemView.SelectionMode.SingleSelection
        )

        tablo.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )

    # TABLOYA KAYIT EKLEME

    def tabloya_ekle(self, tablo, bilgiler):

        satir = tablo.rowCount()
        tablo.insertRow(satir)

        for sutun, bilgi in enumerate(bilgiler):

            tablo.setItem(
                satir,
                sutun,
                QTableWidgetItem(str(bilgi if bilgi is not None else ""))
            )

    # ANA SAYFA

    def ana_sayfa_olustur(self):

        sayfa = QWidget()
        layout = QVBoxLayout(sayfa)

        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        self.baslik_olustur(
            "Ana Sayfa",
            "Kargo yönetim paneline hoş geldiniz.",
            layout
        )

        kart_layout = QGridLayout()
        kart_layout.setSpacing(15)

        kartlar = [
            ("Toplam Gönderi", "#2980B9"),
            ("Teslim Edildi", "#27AE60"),
            ("Yolda", "#E67E22"),
            ("Toplam Kurye", "#8E44AD")
        ]

        self.ana_etiketleri = []

        for index, (baslik, renk) in enumerate(kartlar):

            kart = QFrame()
            kart.setMinimumHeight(130)

            kart.setStyleSheet(f"""
                QFrame {{
                    background-color: {renk};
                    border-radius: 10px;
                }}
            """)

            kart_icerik = QVBoxLayout(kart)

            kart_baslik = QLabel(baslik)
            kart_baslik.setStyleSheet("""
                color: white;
                font-size: 15px;
                font-weight: bold;
            """)

            kart_sayi = QLabel("0")
            kart_sayi.setStyleSheet("""
                color: white;
                font-size: 28px;
                font-weight: bold;
            """)

            kart_icerik.addWidget(kart_baslik)
            kart_icerik.addWidget(kart_sayi)

            kart_layout.addWidget(kart, index // 2, index % 2)

            self.ana_etiketleri.append(kart_sayi)

        layout.addLayout(kart_layout)
        layout.addStretch()

        self.sayfalar.addWidget(sayfa)

    def ana_istatistikleri_guncelle(self):

        rapor = genel_rapor_getir()

        if not rapor:
            return

        kuryeler = kuryeleri_getir()

        kurye_sayisi = len(kuryeler) if kuryeler else 0

        degerler = [
            rapor.get("toplam", 0),
            rapor.get("teslim_edilen", 0),
            rapor.get("yolda", 0),
            kurye_sayisi
        ]

        for etiket, deger in zip(self.ana_etiketleri, degerler):
            etiket.setText(str(deger))

    # MÜŞTERİLER SAYFASI

    def musteriler_sayfasi_olustur(self):

        sayfa = QWidget()
        layout = QVBoxLayout(sayfa)

        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(15)

        self.baslik_olustur(
            "Müşteri Yönetimi",
            "Müşteri bilgilerini ekleyebilir ve yönetebilirsiniz.",
            layout
        )

        form_baslik = QLabel("Yeni Müşteri Ekle")
        form_baslik.setStyleSheet("""
            color: #17243A;
            font-size: 18px;
            font-weight: bold;
        """)

        layout.addWidget(form_baslik)

        self.ad_input = QLineEdit()
        self.ad_input.setPlaceholderText("Müşteri adı soyadı")

        self.telefon_input = QLineEdit()
        self.telefon_input.setPlaceholderText("Telefon numarası")

        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("E-posta adresi")

        self.adres_input = QLineEdit()
        self.adres_input.setPlaceholderText("Müşteri adresi")

        for alan in [
            self.ad_input,
            self.telefon_input,
            self.email_input,
            self.adres_input
        ]:

            alan.setMinimumHeight(38)
            layout.addWidget(alan)

        ekle_butonu = QPushButton("Müşteri Ekle")
        ekle_butonu.setMinimumHeight(40)
        ekle_butonu.clicked.connect(self.musteri_ekle)

        layout.addWidget(ekle_butonu)

        layout.addWidget(QLabel("Müşteri Listesi"))

        self.musteri_tablosu = QTableWidget()

        self.tablo_ayarla(
            self.musteri_tablosu,
            4,
            ["Ad Soyad", "Telefon", "E-posta", "Adres"]
        )

        layout.addWidget(self.musteri_tablosu)

        sil_butonu = QPushButton("Seçili Müşteriyi Sil")
        sil_butonu.setMinimumHeight(40)
        sil_butonu.clicked.connect(self.musteri_sil)

        layout.addWidget(sil_butonu)

        self.sayfalar.addWidget(sayfa)

        self.musterileri_yukle()

    def musterileri_yukle(self):

        self.musteri_tablosu.setRowCount(0)

        musteriler = musterileri_getir()

        if musteriler is None:
            QMessageBox.critical(
                self,
                "Hata",
                "Müşteriler veritabanından getirilemedi."
            )
            return

        for musteri in musteriler:

            musteri_id, ad, soyad, telefon, email, adres = musteri

            satir = self.musteri_tablosu.rowCount()
            self.musteri_tablosu.insertRow(satir)

            ad_item = QTableWidgetItem(f"{ad} {soyad}")
            ad_item.setData(Qt.ItemDataRole.UserRole, musteri_id)

            self.musteri_tablosu.setItem(satir, 0, ad_item)

            self.musteri_tablosu.setItem(
                satir, 1, QTableWidgetItem(str(telefon or ""))
            )

            self.musteri_tablosu.setItem(
                satir, 2, QTableWidgetItem(str(email or ""))
            )

            self.musteri_tablosu.setItem(
                satir, 3, QTableWidgetItem(str(adres or ""))
            )

    def musteri_ekle(self):

        tam_ad = self.ad_input.text().strip()
        telefon = self.telefon_input.text().strip()
        email = self.email_input.text().strip()
        adres = self.adres_input.text().strip()

        if not all([tam_ad, telefon, email, adres]):

            QMessageBox.warning(
                self,
                "Eksik Bilgi",
                "Lütfen bütün alanları doldurun."
            )
            return

        ad_parcalari = tam_ad.split(maxsplit=1)

        if len(ad_parcalari) < 2:

            QMessageBox.warning(
                self,
                "Eksik Bilgi",
                "Lütfen müşterinin adını ve soyadını girin."
            )
            return

        ad = ad_parcalari[0]
        soyad = ad_parcalari[1]

        sonuc = db_musteri_ekle(
            ad,
            soyad,
            telefon,
            email,
            adres
        )

        if sonuc:

            QMessageBox.information(
                self,
                "Başarılı",
                "Müşteri başarıyla eklendi."
            )

            self.ad_input.clear()
            self.telefon_input.clear()
            self.email_input.clear()
            self.adres_input.clear()

            self.musterileri_yukle()

        else:

            QMessageBox.critical(
                self,
                "Hata",
                "Müşteri eklenirken bir hata oluştu."
            )

    def musteri_sil(self):

        satir = self.musteri_tablosu.currentRow()

        if satir < 0:
            QMessageBox.warning(
                self,
                "Uyarı",
                "Lütfen silmek istediğiniz müşteriyi seçin."
            )
            return

        musteri_id = self.musteri_tablosu.item(
            satir, 0
        ).data(Qt.ItemDataRole.UserRole)

        cevap = QMessageBox.question(
            self,
            "Müşteri Silme",
            "Seçili müşteriyi silmek istediğinize emin misiniz?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No
        )

        if cevap == QMessageBox.StandardButton.Yes:

            sonuc = db_musteri_sil(musteri_id)

            if sonuc:

                self.musterileri_yukle()

                QMessageBox.information(
                    self,
                    "Başarılı",
                    "Müşteri başarıyla silindi."
                )

            else:

                QMessageBox.warning(
                    self,
                    "Hata",
                    "Müşteri silinemedi. Bu müşteriye bağlı gönderiler olabilir."
                )

    # GÖNDERİLER SAYFASI

    def gonderiler_sayfasi_olustur(self):

        sayfa = QWidget()
        layout = QVBoxLayout(sayfa)

        layout.setContentsMargins(25, 20, 25, 15)
        layout.setSpacing(8)

        self.baslik_olustur(
            "Gönderi Yönetimi",
            "Gönderileri oluşturabilir ve yönetebilirsiniz.",
            layout
        )

        layout.addWidget(QLabel("Yeni Gönderi Oluştur"))

        form_layout = QGridLayout()
        form_layout.setSpacing(8)

        self.takip_input = QLineEdit()
        self.takip_input.setPlaceholderText("Takip numarası")

        self.tarih_input = QLineEdit()
        self.tarih_input.setPlaceholderText("Tarih (YYYY-MM-DD)")

        self.agirlik_input = QLineEdit()
        self.agirlik_input.setPlaceholderText("Ağırlık (kg)")

        self.teslimat_input = QLineEdit()
        self.teslimat_input.setPlaceholderText("Teslimat adresi")

        self.musteri_id_input = QLineEdit()
        self.musteri_id_input.setPlaceholderText("Müşteri ID")

        self.cikis_sube_input = QLineEdit()
        self.cikis_sube_input.setPlaceholderText("Çıkış şube ID")

        self.varis_sube_input = QLineEdit()
        self.varis_sube_input.setPlaceholderText("Varış şube ID")

        self.tarife_id_input = QLineEdit()
        self.tarife_id_input.setPlaceholderText("Tarife ID")

        self.kurye_id_input = QLineEdit()
        self.kurye_id_input.setPlaceholderText("Kurye ID")

        self.durum_combo = QComboBox()
        self.durum_combo.addItems([
            "Hazırlanıyor",
            "Yolda",
            "Dağıtımda",
            "Teslim Edildi",
            "Beklemede"
        ])

        form_layout.addWidget(self.takip_input, 0, 0)
        form_layout.addWidget(self.tarih_input, 0, 1)

        form_layout.addWidget(self.agirlik_input, 1, 0)
        form_layout.addWidget(self.teslimat_input, 1, 1)

        form_layout.addWidget(self.musteri_id_input, 2, 0)
        form_layout.addWidget(self.cikis_sube_input, 2, 1)

        form_layout.addWidget(self.varis_sube_input, 3, 0)
        form_layout.addWidget(self.tarife_id_input, 3, 1)

        form_layout.addWidget(self.kurye_id_input, 4, 0)
        form_layout.addWidget(self.durum_combo, 4, 1)

        layout.addLayout(form_layout)

        ekle_butonu = QPushButton("Gönderi Oluştur")
        ekle_butonu.setMinimumHeight(35)
        ekle_butonu.clicked.connect(self.gonderi_ekle)

        layout.addWidget(ekle_butonu)

        layout.addWidget(QLabel("Gönderi Listesi"))

        self.gonderi_tablosu = QTableWidget()

        self.tablo_ayarla(
            self.gonderi_tablosu,
            7,
            [
                "Gönderi ID",
                "Takip No",
                "Müşteri ID",
                "Gönderim Tarihi",
                "Ağırlık",
                "Teslimat Adresi",
                "Gönderi Durumu"
            ]
        )

        layout.addWidget(self.gonderi_tablosu, 1)

        sil_butonu = QPushButton("Seçili Gönderiyi Sil")
        sil_butonu.setMinimumHeight(35)
        sil_butonu.clicked.connect(self.gonderi_sil)

        layout.addWidget(sil_butonu)

        self.sayfalar.addWidget(sayfa)

        self.gonderileri_yukle()

    def gonderileri_yukle(self):

        self.gonderi_tablosu.setRowCount(0)

        gonderiler = gonderileri_getir()

        if gonderiler is None:
            QMessageBox.warning(
                self,
                "Hata",
                "Gönderiler veritabanından getirilemedi."
            )
            return

        for gonderi in gonderiler:

            bilgiler = [
                gonderi[0],
                gonderi[1],
                gonderi[6],
                gonderi[2],
                gonderi[3],
                gonderi[4],
                gonderi[5]
            ]

            satir = self.gonderi_tablosu.rowCount()
            self.gonderi_tablosu.insertRow(satir)

            for sutun, bilgi in enumerate(bilgiler):

                item = QTableWidgetItem(str(bilgi))

                if sutun == 0:
                    item.setData(
                        Qt.ItemDataRole.UserRole,
                        gonderi[0]
                    )

                self.gonderi_tablosu.setItem(
                    satir,
                    sutun,
                    item
                )

    def gonderi_ekle(self):

        takip = self.takip_input.text().strip()
        tarih = self.tarih_input.text().strip()
        agirlik = self.agirlik_input.text().strip()
        adres = self.teslimat_input.text().strip()
        musteri_id = self.musteri_id_input.text().strip()
        cikis_sube = self.cikis_sube_input.text().strip()
        varis_sube = self.varis_sube_input.text().strip()
        tarife_id = self.tarife_id_input.text().strip()
        kurye_id = self.kurye_id_input.text().strip()
        durum = self.durum_combo.currentText()

        if not all([
            takip,
            tarih,
            agirlik,
            adres,
            musteri_id,
            cikis_sube,
            varis_sube,
            tarife_id,
            kurye_id
        ]):

            QMessageBox.warning(
                self,
                "Eksik Bilgi",
                "Lütfen bütün alanları doldurun."
            )
            return

        try:

            datetime.strptime(tarih, "%Y-%m-%d")

            agirlik = float(agirlik)
            musteri_id = int(musteri_id)
            cikis_sube = int(cikis_sube)
            varis_sube = int(varis_sube)
            tarife_id = int(tarife_id)
            kurye_id = int(kurye_id)

            if agirlik <= 0:
                raise ValueError("Ağırlık sıfırdan büyük olmalıdır.")

        except ValueError as hata:

            QMessageBox.warning(
                self,
                "Hatalı Bilgi",
                "Tarih, ağırlık ve ID alanlarını doğru girin.\n"
                + str(hata)
            )
            return

        basarili = db_gonderi_ekle(
            takip,
            tarih,
            agirlik,
            adres,
            durum,
            musteri_id,
            cikis_sube,
            varis_sube,
            tarife_id,
            kurye_id
        )

        if basarili:

            self.gonderileri_yukle()

            for alan in [
                self.takip_input,
                self.tarih_input,
                self.agirlik_input,
                self.teslimat_input,
                self.musteri_id_input,
                self.cikis_sube_input,
                self.varis_sube_input,
                self.tarife_id_input,
                self.kurye_id_input
            ]:
                alan.clear()

            self.durum_combo.setCurrentIndex(0)

            QMessageBox.information(
                self,
                "Başarılı",
                "Gönderi veritabanına kaydedildi."
            )

            self.raporlari_guncelle()
            self.ana_istatistikleri_guncelle()

        else:

            QMessageBox.warning(
                self,
                "Hata",
                "Gönderi kaydedilemedi. Terminaldeki hata mesajını kontrol edin."
            )

    def gonderi_sil(self):

        satir = self.gonderi_tablosu.currentRow()

        if satir < 0:
            QMessageBox.warning(
                self,
                "Uyarı",
                "Lütfen bir gönderi seçin."
            )
            return

        gonderi_id = self.gonderi_tablosu.item(
            satir, 0
        ).text()

        cevap = QMessageBox.question(
            self,
            "Gönderi Silme",
            "Seçili gönderiyi silmek istiyor musunuz?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No
        )

        if cevap == QMessageBox.StandardButton.Yes:

            basarili = db_gonderi_sil(int(gonderi_id))

            if basarili:

                self.gonderileri_yukle()

                QMessageBox.information(
                    self,
                    "Başarılı",
                    "Gönderi veritabanından silindi."
                )

                self.raporlari_guncelle()
                self.ana_istatistikleri_guncelle()

            else:

                QMessageBox.warning(
                    self,
                    "Hata",
                    "Gönderi silinemedi. İlişkili kayıtları kontrol edin."
                )

    # KARGO TAKİP SAYFASI

    def kargo_takip_sayfasi_olustur(self):

        sayfa = QWidget()
        layout = QVBoxLayout(sayfa)

        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        self.baslik_olustur(
            "Kargo Takip",
            "Takip numarası ile gönderinizin durumunu sorgulayabilirsiniz.",
            layout
        )

        layout.addWidget(QLabel("Takip Numarası"))

        self.arama_input = QLineEdit()
        self.arama_input.setPlaceholderText(
            "Takip numaranızı giriniz..."
        )
        self.arama_input.setMinimumHeight(42)

        layout.addWidget(self.arama_input)

        ara_butonu = QPushButton("Kargoyu Sorgula")
        ara_butonu.setMinimumHeight(42)
        ara_butonu.clicked.connect(self.kargo_sorgula)

        layout.addWidget(ara_butonu)

        sonuc_baslik = QLabel("Gönderi Bilgileri")
        sonuc_baslik.setStyleSheet("""
            color: #17243A;
            font-size: 19px;
            font-weight: bold;
        """)

        layout.addWidget(sonuc_baslik)

        self.sonuc_alani = QFrame()
        self.sonuc_alani.setStyleSheet("""
            QFrame {
                background-color: #F2F5F9;
                border: 1px solid #D5DDE8;
                border-radius: 10px;
            }
        """)

        sonuc_layout = QVBoxLayout(self.sonuc_alani)

        self.sonuc_takip = QLabel("Takip No: -")
        self.sonuc_gonderici = QLabel("Gönderi ID: -")
        self.sonuc_alici = QLabel("Gönderim Tarihi: -")
        self.sonuc_adres = QLabel("Teslimat Adresi: -")
        self.sonuc_durum = QLabel("Gönderi Durumu: -")

        for etiket in [
            self.sonuc_takip,
            self.sonuc_gonderici,
            self.sonuc_alici,
            self.sonuc_adres,
            self.sonuc_durum
        ]:

            etiket.setStyleSheet("""
                color: #17243A;
                font-size: 14px;
                padding: 8px;
            """)

            sonuc_layout.addWidget(etiket)

        layout.addWidget(self.sonuc_alani)

        layout.addWidget(QLabel("Takip Hareketleri"))

        self.takip_hareketleri = QTableWidget()

        self.tablo_ayarla(
            self.takip_hareketleri,
            2,
            ["Tarih ve Saat", "Açıklama"]
        )

        layout.addWidget(self.takip_hareketleri)

        layout.addStretch()

        self.sayfalar.addWidget(sayfa)

    def kargo_sorgula(self):

        takip = self.arama_input.text().strip()

        if not takip:

            QMessageBox.warning(
                self,
                "Eksik Bilgi",
                "Lütfen takip numarası giriniz."
            )
            return

        sonuc = db_kargo_sorgula(takip)

        if not sonuc or not sonuc[0]:

            QMessageBox.warning(
                self,
                "Gönderi Bulunamadı",
                "Bu takip numarasına ait gönderi bulunamadı."
            )
            return

        gonderi, olaylar = sonuc

        self.sonuc_takip.setText(
            f"Takip No: {gonderi[1]}"
        )

        self.sonuc_gonderici.setText(
            f"Gönderi ID: {gonderi[0]}"
        )

        self.sonuc_alici.setText(
            f"Gönderim Tarihi: {gonderi[2]}"
        )

        self.sonuc_adres.setText(
            f"Teslimat Adresi: {gonderi[4]}"
        )

        self.sonuc_durum.setText(
            f"Gönderi Durumu: {gonderi[5]}"
        )

        self.takip_hareketleri.setRowCount(0)

        if olaylar:

            for olay in olaylar:

                self.tabloya_ekle(
                    self.takip_hareketleri,
                    [olay[1], olay[2]]
                )

        else:

            QMessageBox.information(
                self,
                "Bilgi",
                "Bu gönderi için henüz takip hareketi bulunmuyor."
            )

    # KURYELER SAYFASI

    def kuryeler_sayfasi_olustur(self):

        sayfa = QWidget()
        layout = QVBoxLayout(sayfa)

        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(12)

        self.baslik_olustur(
            "Kurye Yönetimi",
            "Kurye bilgilerini ekleyebilir ve yönetebilirsiniz.",
            layout
        )

        layout.addWidget(QLabel("Yeni Kurye Ekle"))

        self.kurye_ad_input = QLineEdit()
        self.kurye_ad_input.setPlaceholderText("Kurye adı")

        self.kurye_soyad_input = QLineEdit()
        self.kurye_soyad_input.setPlaceholderText("Kurye soyadı")

        self.kurye_telefon_input = QLineEdit()
        self.kurye_telefon_input.setPlaceholderText("Telefon numarası")

        self.kurye_sube_input = QLineEdit()
        self.kurye_sube_input.setPlaceholderText("Şube ID")

        self.kurye_arac_input = QLineEdit()
        self.kurye_arac_input.setPlaceholderText("Araç ID")

        for alan in [
            self.kurye_ad_input,
            self.kurye_soyad_input,
            self.kurye_telefon_input,
            self.kurye_sube_input,
            self.kurye_arac_input
        ]:

            alan.setMinimumHeight(35)
            layout.addWidget(alan)

        ekle_butonu = QPushButton("Kurye Ekle")
        ekle_butonu.setMinimumHeight(38)
        ekle_butonu.clicked.connect(self.kurye_ekle)

        layout.addWidget(ekle_butonu)

        layout.addWidget(QLabel("Kurye Listesi"))

        self.kurye_tablosu = QTableWidget()

        self.tablo_ayarla(
            self.kurye_tablosu,
            5,
            ["Ad", "Soyad", "Telefon", "Şube ID", "Araç ID"]
        )

        layout.addWidget(self.kurye_tablosu)

        sil_butonu = QPushButton("Seçili Kuryeyi Sil")
        sil_butonu.setMinimumHeight(38)
        sil_butonu.clicked.connect(self.kurye_sil)

        layout.addWidget(sil_butonu)

        self.sayfalar.addWidget(sayfa)

        self.kuryeleri_yukle()

    def kuryeleri_yukle(self):

        self.kurye_tablosu.setRowCount(0)

        kuryeler = kuryeleri_getir()

        if kuryeler is None:

            QMessageBox.warning(
                self,
                "Hata",
                "Kuryeler veritabanından getirilemedi."
            )
            return

        for kurye in kuryeler:

            kurye_id, ad, soyad, telefon, sube_id, arac_id = kurye

            satir = self.kurye_tablosu.rowCount()
            self.kurye_tablosu.insertRow(satir)

            item = QTableWidgetItem(str(ad))
            item.setData(Qt.ItemDataRole.UserRole, kurye_id)

            self.kurye_tablosu.setItem(satir, 0, item)

            self.kurye_tablosu.setItem(
                satir, 1, QTableWidgetItem(str(soyad))
            )

            self.kurye_tablosu.setItem(
                satir, 2, QTableWidgetItem(str(telefon))
            )

            self.kurye_tablosu.setItem(
                satir, 3, QTableWidgetItem(str(sube_id))
            )

            self.kurye_tablosu.setItem(
                satir, 4, QTableWidgetItem(str(arac_id))
            )

    def kurye_ekle(self):

        ad = self.kurye_ad_input.text().strip()
        soyad = self.kurye_soyad_input.text().strip()
        telefon = self.kurye_telefon_input.text().strip()
        sube = self.kurye_sube_input.text().strip()
        arac = self.kurye_arac_input.text().strip()

        if not all([ad, soyad, telefon, sube, arac]):

            QMessageBox.warning(
                self,
                "Eksik Bilgi",
                "Lütfen bütün alanları doldurun."
            )
            return

        try:

            sube_id = int(sube)
            arac_id = int(arac)

        except ValueError:

            QMessageBox.warning(
                self,
                "Hatalı Bilgi",
                "Şube ID ve Araç ID sayısal olmalıdır."
            )
            return

        sonuc = db_kurye_ekle(
            ad,
            soyad,
            telefon,
            sube_id,
            arac_id
        )

        if sonuc:

            QMessageBox.information(
                self,
                "Başarılı",
                "Kurye veritabanına eklendi."
            )

            self.kurye_ad_input.clear()
            self.kurye_soyad_input.clear()
            self.kurye_telefon_input.clear()
            self.kurye_sube_input.clear()
            self.kurye_arac_input.clear()

            self.kuryeleri_yukle()
            self.raporlari_guncelle()
            self.ana_istatistikleri_guncelle()

        else:

            QMessageBox.warning(
                self,
                "Hata",
                "Kurye eklenemedi. Şube ve araç ID değerlerini kontrol edin."
            )

    def kurye_sil(self):

        satir = self.kurye_tablosu.currentRow()

        if satir < 0:

            QMessageBox.warning(
                self,
                "Uyarı",
                "Lütfen silmek istediğiniz kuryeyi seçin."
            )
            return

        kurye_id = self.kurye_tablosu.item(
            satir, 0
        ).data(Qt.ItemDataRole.UserRole)

        cevap = QMessageBox.question(
            self,
            "Kurye Silme",
            "Seçili kuryeyi silmek istediğinize emin misiniz?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No
        )

        if cevap == QMessageBox.StandardButton.Yes:

            sonuc = db_kurye_sil(kurye_id)

            if sonuc:

                self.kuryeleri_yukle()
                self.raporlari_guncelle()
                self.ana_istatistikleri_guncelle()

                QMessageBox.information(
                    self,
                    "Başarılı",
                    "Kurye veritabanından silindi."
                )

            else:

                QMessageBox.warning(
                    self,
                    "Hata",
                    "Kurye silinemedi. İlişkili kayıtları kontrol edin."
                )

    # ARAÇLAR SAYFASI

    def araclar_sayfasi_olustur(self):

        sayfa = QWidget()
        layout = QVBoxLayout(sayfa)

        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(15)

        self.baslik_olustur(
            "Araç Yönetimi",
            "Kargo araçlarını ekleyebilir ve yönetebilirsiniz.",
            layout
        )

        layout.addWidget(QLabel("Yeni Araç Ekle"))

        self.plaka_input = QLineEdit()
        self.plaka_input.setPlaceholderText("Araç plakası")

        layout.addWidget(self.plaka_input)

        self.arac_durum_combo = QComboBox()
        self.arac_durum_combo.addItems([
            "Musait",
            "Dagitimda",
            "Bakimda"
        ])

        layout.addWidget(self.arac_durum_combo)

        ekle_butonu = QPushButton("Araç Ekle")
        ekle_butonu.setMinimumHeight(40)
        ekle_butonu.clicked.connect(self.arac_ekle)

        layout.addWidget(ekle_butonu)

        layout.addWidget(QLabel("Araç Listesi"))

        self.arac_tablosu = QTableWidget()

        self.tablo_ayarla(
            self.arac_tablosu,
            2,
            ["Plaka", "Araç Durumu"]
        )

        layout.addWidget(self.arac_tablosu)

        sil_butonu = QPushButton("Seçili Aracı Sil")
        sil_butonu.setMinimumHeight(40)
        sil_butonu.clicked.connect(self.arac_sil)

        layout.addWidget(sil_butonu)

        self.sayfalar.addWidget(sayfa)

        self.araclari_yukle()

    def araclari_yukle(self):

        self.arac_tablosu.setRowCount(0)

        araclar = araclari_getir()

        if araclar is None:

            QMessageBox.warning(
                self,
                "Hata",
                "Araçlar veritabanından getirilemedi."
            )
            return

        for arac in araclar:

            arac_id, plaka, durum = arac

            satir = self.arac_tablosu.rowCount()
            self.arac_tablosu.insertRow(satir)

            item = QTableWidgetItem(str(plaka))
            item.setData(Qt.ItemDataRole.UserRole, arac_id)

            self.arac_tablosu.setItem(satir, 0, item)

            self.arac_tablosu.setItem(
                satir, 1, QTableWidgetItem(str(durum))
            )

    def arac_ekle(self):

        plaka = self.plaka_input.text().strip().upper()
        durum = self.arac_durum_combo.currentText()

        if not plaka:

            QMessageBox.warning(
                self,
                "Eksik Bilgi",
                "Lütfen araç plakasını girin."
            )
            return

        sonuc = db_arac_ekle(plaka, durum)

        if sonuc:

            QMessageBox.information(
                self,
                "Başarılı",
                "Araç veritabanına eklendi."
            )

            self.plaka_input.clear()
            self.arac_durum_combo.setCurrentIndex(0)

            self.araclari_yukle()

        else:

            QMessageBox.warning(
                self,
                "Hata",
                "Araç eklenemedi. Plaka bilgisini kontrol edin."
            )

    def arac_sil(self):

        satir = self.arac_tablosu.currentRow()

        if satir < 0:

            QMessageBox.warning(
                self,
                "Uyarı",
                "Lütfen silmek istediğiniz aracı seçin."
            )
            return

        arac_id = self.arac_tablosu.item(
            satir, 0
        ).data(Qt.ItemDataRole.UserRole)

        cevap = QMessageBox.question(
            self,
            "Araç Silme",
            "Seçili aracı silmek istediğinize emin misiniz?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No
        )

        if cevap == QMessageBox.StandardButton.Yes:

            sonuc = db_arac_sil(arac_id)

            if sonuc:

                self.araclari_yukle()

                QMessageBox.information(
                    self,
                    "Başarılı",
                    "Araç veritabanından silindi."
                )

            else:

                QMessageBox.warning(
                    self,
                    "Hata",
                    "Araç silinemedi. Bu araca bağlı kurye kaydı olabilir."
                )

    # RAPORLAR SAYFASI

    def raporlar_sayfasi_olustur(self):

        sayfa = QWidget()
        layout = QVBoxLayout(sayfa)

        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        self.baslik_olustur(
            "Raporlar",
            "Kargo operasyonlarına ait genel istatistikleri görüntüleyebilirsiniz.",
            layout
        )

        kart_layout = QHBoxLayout()
        kart_layout.setSpacing(15)

        raporlar = [
            ("Toplam Gönderi", "#2980B9"),
            ("Teslim Edilen", "#27AE60"),
            ("Yolda", "#E67E22"),
            ("Toplam Kurye", "#8E44AD")
        ]

        self.rapor_etiketleri = []

        for baslik, renk in raporlar:

            kart = QFrame()
            kart.setMinimumHeight(130)

            kart.setStyleSheet(f"""
                QFrame {{
                    background-color: {renk};
                    border-radius: 10px;
                }}
            """)

            kart_layout_ici = QVBoxLayout(kart)

            etiket_baslik = QLabel(baslik)
            etiket_baslik.setStyleSheet("""
                color: white;
                font-size: 14px;
                font-weight: bold;
            """)

            etiket_sayi = QLabel("0")
            etiket_sayi.setStyleSheet("""
                color: white;
                font-size: 28px;
                font-weight: bold;
            """)

            kart_layout_ici.addWidget(etiket_baslik)
            kart_layout_ici.addWidget(etiket_sayi)

            kart_layout.addWidget(kart)

            self.rapor_etiketleri.append(etiket_sayi)

        layout.addLayout(kart_layout)

        layout.addWidget(QLabel("Gönderi Durum Raporu"))

        self.rapor_tablosu = QTableWidget()

        self.tablo_ayarla(
            self.rapor_tablosu,
            2,
            ["Gönderi Durumu", "Gönderi Sayısı"]
        )

        layout.addWidget(self.rapor_tablosu)

        yenile_butonu = QPushButton("Raporları Yenile")
        yenile_butonu.setMinimumHeight(40)
        yenile_butonu.clicked.connect(self.raporlari_guncelle)

        layout.addWidget(yenile_butonu)

        layout.addStretch()

        self.sayfalar.addWidget(sayfa)

    def raporlari_guncelle(self):

        rapor = genel_rapor_getir()

        if not rapor:
            return

        toplam = rapor.get("toplam", 0)
        teslim = rapor.get("teslim_edilen", 0)
        yolda = rapor.get("yolda", 0)

        kuryeler = kuryeleri_getir()
        kurye_sayisi = len(kuryeler) if kuryeler else 0

        degerler = [
            toplam,
            teslim,
            yolda,
            kurye_sayisi
        ]

        for etiket, deger in zip(self.rapor_etiketleri, degerler):
            etiket.setText(str(deger))

        self.rapor_tablosu.setRowCount(0)

        durumlar = durum_raporu_getir()

        if durumlar:

            for durum, sayi in durumlar:

                self.tabloya_ekle(
                    self.rapor_tablosu,
                    [durum, sayi]
                )

    # SAYFA DEĞİŞTİRME

    def sayfa_degistir(self, index):

        self.sayfalar.setCurrentIndex(index)

        if index == 0:
            self.ana_istatistikleri_guncelle()

        elif index == 1:
            self.musterileri_yukle()

        elif index == 2:
            self.gonderileri_yukle()

        elif index == 4:
            self.kuryeleri_yukle()

        elif index == 5:
            self.araclari_yukle()

        elif index == 6:
            self.raporlari_guncelle()


if __name__ == "__main__":

    uygulama = QApplication(sys.argv)

    pencere = Dashboard()
    pencere.show()

    sys.exit(uygulama.exec())


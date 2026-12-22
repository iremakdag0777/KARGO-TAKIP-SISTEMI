
from PySide6.QtWidgets import (
    QWidget, QHBoxLayout, QVBoxLayout,
    QLabel, QFrame, QPushButton,
    QStackedWidget, QLineEdit,
    QTableWidget, QTableWidgetItem,
    QMessageBox, QAbstractItemView,
    QComboBox, QHeaderView
)
from PySide6.QtCore import Qt

from database.musteri_islemleri import (
    musterileri_getir,
    musteri_ekle as db_musteri_ekle,
    musteri_sil as db_musteri_sil
)


class Dashboard(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Kargo Takip Sistemi")
        self.resize(1200, 750)

        self.arayuzu_olustur()

    # ANA ARAYÜZ
    def arayuzu_olustur(self):

        ana_layout = QHBoxLayout(self)
        ana_layout.setContentsMargins(0, 0, 0, 0)
        ana_layout.setSpacing(0)

        # SOL MENÜ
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

        # SAYFA ALANI
        self.sayfalar = QStackedWidget()

        self.ana_sayfa_olustur()
        self.musteriler_sayfasi_olustur()
        self.gonderiler_sayfasi_olustur()
        self.kargo_takip_sayfasi_olustur()
        self.kuryeler_sayfasi_olustur()
        self.araclar_sayfasi_olustur()
        self.raporlar_sayfasi_olustur()

        # MENÜ BUTONLARI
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
                QTableWidgetItem(str(bilgi))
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

        kart_layout = QHBoxLayout()
        kart_layout.setSpacing(15)

        kartlar = [
            ("Toplam Gönderi", "250", "#2980B9"),
            ("Dağıtımda", "85", "#E67E22"),
            ("Teslim Edildi", "140", "#27AE60"),
            ("Beklemede", "25", "#8E44AD")
        ]

        for kart_baslik_metni, sayi, renk in kartlar:

            kart = QFrame()
            kart.setMinimumHeight(130)

            kart.setStyleSheet(f"""
                QFrame {{
                    background-color: {renk};
                    border-radius: 10px;
                }}
            """)

            kart_icerik = QVBoxLayout(kart)

            kart_baslik = QLabel(kart_baslik_metni)
            kart_baslik.setStyleSheet("""
                color: white;
                font-size: 15px;
                font-weight: bold;
            """)

            kart_sayi = QLabel(sayi)
            kart_sayi.setStyleSheet("""
                color: white;
                font-size: 28px;
                font-weight: bold;
            """)

            kart_icerik.addWidget(kart_baslik)
            kart_icerik.addWidget(kart_sayi)

            kart_layout.addWidget(kart)

        layout.addLayout(kart_layout)
        layout.addStretch()

        self.sayfalar.addWidget(sayfa)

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
            alan.setStyleSheet("""
                QLineEdit {
                    border: 1px solid #CCCCCC;
                    border-radius: 6px;
                    padding: 8px;
                    font-size: 13px;
                }
            """)

            layout.addWidget(alan)

        ekle_butonu = QPushButton("Müşteri Ekle")
        ekle_butonu.setMinimumHeight(40)
        ekle_butonu.setStyleSheet("""
            QPushButton {
                background-color: #2980B9;
                color: white;
                border: none;
                border-radius: 6px;
                font-weight: bold;
            }
        """)

        ekle_butonu.clicked.connect(self.musteri_ekle)
        layout.addWidget(ekle_butonu)

        tablo_baslik = QLabel("Müşteri Listesi")
        tablo_baslik.setStyleSheet("""
            color: #17243A;
            font-size: 18px;
            font-weight: bold;
        """)

        layout.addWidget(tablo_baslik)

        self.musteri_tablosu = QTableWidget()

        self.tablo_ayarla(
            self.musteri_tablosu,
            4,
            ["Ad Soyad", "Telefon", "E-posta", "Adres"]
        )

        layout.addWidget(self.musteri_tablosu)

        sil_butonu = QPushButton("Seçili Müşteriyi Sil")
        sil_butonu.setMinimumHeight(40)
        sil_butonu.setStyleSheet("""
            QPushButton {
                background-color: #C0392B;
                color: white;
                border: none;
                border-radius: 6px;
                font-weight: bold;
            }
        """)

        sil_butonu.clicked.connect(self.musteri_sil)
        layout.addWidget(sil_butonu)

        self.sayfalar.addWidget(sayfa)

        self.musterileri_yukle()

    # MÜŞTERİLERİ VERİTABANINDAN GETİRME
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
                satir, 1, QTableWidgetItem(telefon or "")
            )
            self.musteri_tablosu.setItem(
                satir, 2, QTableWidgetItem(email or "")
            )
            self.musteri_tablosu.setItem(
                satir, 3, QTableWidgetItem(adres or "")
            )

    # MÜŞTERİ EKLEME
    def musteri_ekle(self):

        tam_ad = self.ad_input.text().strip()
        telefon = self.telefon_input.text().strip()
        email = self.email_input.text().strip()
        adres = self.adres_input.text().strip()

        if not tam_ad or not telefon or not email or not adres:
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
            ad, soyad, telefon, email, adres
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

    # MÜŞTERİ SİLME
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

                QMessageBox.information(
                    self,
                    "Başarılı",
                    "Müşteri başarıyla silindi."
                )

                self.musterileri_yukle()

            else:

                QMessageBox.critical(
                    self,
                    "Hata",
                    "Müşteri silinemedi. Bu müşteriye bağlı gönderiler olabilir."
                )

    # GÖNDERİLER SAYFASI
    def gonderiler_sayfasi_olustur(self):

        sayfa = QWidget()
        layout = QVBoxLayout(sayfa)

        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(15)

        self.baslik_olustur(
            "Gönderi Yönetimi",
            "Gönderileri oluşturabilir ve yönetebilirsiniz.",
            layout
        )

        form_baslik = QLabel("Yeni Gönderi Oluştur")
        form_baslik.setStyleSheet("""
            color: #17243A;
            font-size: 18px;
            font-weight: bold;
        """)

        layout.addWidget(form_baslik)

        self.takip_input = QLineEdit()
        self.takip_input.setPlaceholderText("Takip numarası")

        self.gonderici_input = QLineEdit()
        self.gonderici_input.setPlaceholderText("Gönderici adı soyadı")

        self.alici_input = QLineEdit()
        self.alici_input.setPlaceholderText("Alıcı adı soyadı")

        self.teslimat_input = QLineEdit()
        self.teslimat_input.setPlaceholderText("Teslimat adresi")

        self.durum_combo = QComboBox()
        self.durum_combo.addItems([
            "Hazırlanıyor",
            "Yolda",
            "Dağıtımda",
            "Teslim Edildi",
            "Beklemede"
        ])

        for alan in [
            self.takip_input,
            self.gonderici_input,
            self.alici_input,
            self.teslimat_input,
            self.durum_combo
        ]:

            alan.setMinimumHeight(38)
            alan.setStyleSheet("""
                QLineEdit, QComboBox {
                    border: 1px solid #CCCCCC;
                    border-radius: 6px;
                    padding: 8px;
                    font-size: 13px;
                }
            """)

            layout.addWidget(alan)

        ekle_butonu = QPushButton("Gönderi Oluştur")
        ekle_butonu.setMinimumHeight(40)
        ekle_butonu.setStyleSheet("""
            QPushButton {
                background-color: #2980B9;
                color: white;
                border: none;
                border-radius: 6px;
                font-weight: bold;
            }
        """)

        ekle_butonu.clicked.connect(self.gonderi_ekle)
        layout.addWidget(ekle_butonu)

        tablo_baslik = QLabel("Gönderi Listesi")
        tablo_baslik.setStyleSheet("""
            color: #17243A;
            font-size: 18px;
            font-weight: bold;
        """)

        layout.addWidget(tablo_baslik)

        self.gonderi_tablosu = QTableWidget()

        self.tablo_ayarla(
            self.gonderi_tablosu,
            5,
            [
                "Takip No",
                "Gönderici",
                "Alıcı",
                "Teslimat Adresi",
                "Gönderi Durumu"
            ]
        )

        layout.addWidget(self.gonderi_tablosu)

        sil_butonu = QPushButton("Seçili Gönderiyi Sil")
        sil_butonu.setMinimumHeight(40)
        sil_butonu.setStyleSheet("""
            QPushButton {
                background-color: #C0392B;
                color: white;
                border: none;
                border-radius: 6px;
                font-weight: bold;
            }
        """)

        sil_butonu.clicked.connect(self.gonderi_sil)
        layout.addWidget(sil_butonu)

        self.sayfalar.addWidget(sayfa)

    # GÖNDERİ EKLEME
    def gonderi_ekle(self):

        takip = self.takip_input.text().strip()
        gonderici = self.gonderici_input.text().strip()
        alici = self.alici_input.text().strip()
        adres = self.teslimat_input.text().strip()
        durum = self.durum_combo.currentText()

        if not takip or not gonderici or not alici or not adres:
            QMessageBox.warning(
                self,
                "Eksik Bilgi",
                "Lütfen bütün alanları doldurun."
            )
            return

        for satir in range(self.gonderi_tablosu.rowCount()):

            mevcut = self.gonderi_tablosu.item(satir, 0)

            if mevcut and mevcut.text() == takip:
                QMessageBox.warning(
                    self,
                    "Hata",
                    "Bu takip numarası zaten kayıtlı."
                )
                return

        bilgiler = [
            takip,
            gonderici,
            alici,
            adres,
            durum
        ]

        self.tabloya_ekle(self.gonderi_tablosu, bilgiler)

        self.takip_input.clear()
        self.gonderici_input.clear()
        self.alici_input.clear()
        self.teslimat_input.clear()
        self.durum_combo.setCurrentIndex(0)

        QMessageBox.information(
            self,
            "Başarılı",
            "Gönderi arayüze eklendi."
        )

        self.raporlari_guncelle()

    # GÖNDERİ SİLME
    def gonderi_sil(self):

        satir = self.gonderi_tablosu.currentRow()

        if satir < 0:
            QMessageBox.warning(
                self,
                "Uyarı",
                "Lütfen bir gönderi seçin."
            )
            return

        self.gonderi_tablosu.removeRow(satir)

        QMessageBox.information(
            self,
            "Başarılı",
            "Gönderi arayüzden silindi."
        )

        self.raporlari_guncelle()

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

        arama_baslik = QLabel("Takip Numarası")
        arama_baslik.setStyleSheet("""
            color: #17243A;
            font-size: 17px;
            font-weight: bold;
        """)

        layout.addWidget(arama_baslik)

        self.arama_input = QLineEdit()
        self.arama_input.setPlaceholderText(
            "Takip numaranızı giriniz..."
        )
        self.arama_input.setMinimumHeight(42)

        layout.addWidget(self.arama_input)

        ara_butonu = QPushButton("Kargoyu Sorgula")
        ara_butonu.setMinimumHeight(42)
        ara_butonu.setStyleSheet("""
            QPushButton {
                background-color: #2980B9;
                color: white;
                border: none;
                border-radius: 6px;
                font-size: 14px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #21618C;
            }
        """)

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
        self.sonuc_gonderici = QLabel("Gönderici: -")
        self.sonuc_alici = QLabel("Alıcı: -")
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
        layout.addStretch()

        self.sayfalar.addWidget(sayfa)

    # KARGO SORGULAMA
    def kargo_sorgula(self):

        takip = self.arama_input.text().strip()

        if not takip:
            QMessageBox.warning(
                self,
                "Eksik Bilgi",
                "Lütfen takip numarası giriniz."
            )
            return

        bulunan = False

        for satir in range(self.gonderi_tablosu.rowCount()):

            takip_item = self.gonderi_tablosu.item(satir, 0)

            if takip_item and takip_item.text() == takip:

                self.sonuc_takip.setText(
                    "Takip No: " + takip_item.text()
                )

                self.sonuc_gonderici.setText(
                    "Gönderici: " +
                    self.gonderi_tablosu.item(satir, 1).text()
                )

                self.sonuc_alici.setText(
                    "Alıcı: " +
                    self.gonderi_tablosu.item(satir, 2).text()
                )

                self.sonuc_adres.setText(
                    "Teslimat Adresi: " +
                    self.gonderi_tablosu.item(satir, 3).text()
                )

                self.sonuc_durum.setText(
                    "Gönderi Durumu: " +
                    self.gonderi_tablosu.item(satir, 4).text()
                )

                bulunan = True
                break

        if not bulunan:
            QMessageBox.warning(
                self,
                "Gönderi Bulunamadı",
                "Girdiğiniz takip numarasına ait gönderi bulunamadı."
            )

    # KURYELER SAYFASI
    def kuryeler_sayfasi_olustur(self):

        sayfa = QWidget()
        layout = QVBoxLayout(sayfa)

        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(15)

        self.baslik_olustur(
            "Kurye Yönetimi",
            "Kurye bilgilerini ekleyebilir ve yönetebilirsiniz.",
            layout
        )

        form_baslik = QLabel("Yeni Kurye Ekle")
        form_baslik.setStyleSheet("""
            color: #17243A;
            font-size: 18px;
            font-weight: bold;
        """)

        layout.addWidget(form_baslik)

        self.kurye_ad_input = QLineEdit()
        self.kurye_ad_input.setPlaceholderText("Kurye adı soyadı")

        self.kurye_telefon_input = QLineEdit()
        self.kurye_telefon_input.setPlaceholderText("Telefon numarası")

        self.kurye_email_input = QLineEdit()
        self.kurye_email_input.setPlaceholderText("E-posta adresi")

        for alan in [
            self.kurye_ad_input,
            self.kurye_telefon_input,
            self.kurye_email_input
        ]:

            alan.setMinimumHeight(38)
            alan.setStyleSheet("""
                QLineEdit {
                    border: 1px solid #CCCCCC;
                    border-radius: 6px;
                    padding: 8px;
                    font-size: 13px;
                }
            """)

            layout.addWidget(alan)

        ekle_butonu = QPushButton("Kurye Ekle")
        ekle_butonu.setMinimumHeight(40)
        ekle_butonu.setStyleSheet("""
            QPushButton {
                background-color: #2980B9;
                color: white;
                border: none;
                border-radius: 6px;
                font-weight: bold;
            }
        """)

        ekle_butonu.clicked.connect(self.kurye_ekle)
        layout.addWidget(ekle_butonu)

        tablo_baslik = QLabel("Kurye Listesi")
        tablo_baslik.setStyleSheet("""
            color: #17243A;
            font-size: 18px;
            font-weight: bold;
        """)

        layout.addWidget(tablo_baslik)

        self.kurye_tablosu = QTableWidget()

        self.tablo_ayarla(
            self.kurye_tablosu,
            3,
            ["Ad Soyad", "Telefon", "E-posta"]
        )

        layout.addWidget(self.kurye_tablosu)

        sil_butonu = QPushButton("Seçili Kuryeyi Sil")
        sil_butonu.setMinimumHeight(40)
        sil_butonu.setStyleSheet("""
            QPushButton {
                background-color: #C0392B;
                color: white;
                border: none;
                border-radius: 6px;
                font-weight: bold;
            }
        """)

        sil_butonu.clicked.connect(self.kurye_sil)
        layout.addWidget(sil_butonu)

        self.sayfalar.addWidget(sayfa)

    # KURYE EKLEME
    def kurye_ekle(self):

        ad = self.kurye_ad_input.text().strip()
        telefon = self.kurye_telefon_input.text().strip()
        email = self.kurye_email_input.text().strip()

        if not ad or not telefon or not email:
            QMessageBox.warning(
                self,
                "Eksik Bilgi",
                "Lütfen bütün alanları doldurun."
            )
            return

        self.tabloya_ekle(
            self.kurye_tablosu,
            [ad, telefon, email]
        )

        self.kurye_ad_input.clear()
        self.kurye_telefon_input.clear()
        self.kurye_email_input.clear()

        QMessageBox.information(
            self,
            "Başarılı",
            "Kurye arayüze eklendi."
        )

        self.raporlari_guncelle()

    # KURYE SİLME
    def kurye_sil(self):

        satir = self.kurye_tablosu.currentRow()

        if satir < 0:
            QMessageBox.warning(
                self,
                "Uyarı",
                "Lütfen bir kurye seçin."
            )
            return

        self.kurye_tablosu.removeRow(satir)

        QMessageBox.information(
            self,
            "Başarılı",
            "Kurye arayüzden silindi."
        )

        self.raporlari_guncelle()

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

        form_baslik = QLabel("Yeni Araç Ekle")
        form_baslik.setStyleSheet("""
            color: #17243A;
            font-size: 18px;
            font-weight: bold;
        """)

        layout.addWidget(form_baslik)

        self.plaka_input = QLineEdit()
        self.plaka_input.setPlaceholderText("Araç plakası")

        self.marka_input = QLineEdit()
        self.marka_input.setPlaceholderText("Araç markası ve modeli")

        self.arac_turu_combo = QComboBox()
        self.arac_turu_combo.addItems([
            "Kamyonet",
            "Kamyon",
            "Motosiklet",
            "Panelvan"
        ])

        self.arac_durum_combo = QComboBox()
        self.arac_durum_combo.addItems([
            "Müsait",
            "Görevde",
            "Bakımda"
        ])

        for alan in [
            self.plaka_input,
            self.marka_input,
            self.arac_turu_combo,
            self.arac_durum_combo
        ]:

            alan.setMinimumHeight(38)
            alan.setStyleSheet("""
                QLineEdit, QComboBox {
                    border: 1px solid #CCCCCC;
                    border-radius: 6px;
                    padding: 8px;
                    font-size: 13px;
                }
            """)

            layout.addWidget(alan)

        ekle_butonu = QPushButton("Araç Ekle")
        ekle_butonu.setMinimumHeight(40)
        ekle_butonu.setStyleSheet("""
            QPushButton {
                background-color: #2980B9;
                color: white;
                border: none;
                border-radius: 6px;
                font-weight: bold;
            }
        """)

        ekle_butonu.clicked.connect(self.arac_ekle)
        layout.addWidget(ekle_butonu)

        tablo_baslik = QLabel("Araç Listesi")
        tablo_baslik.setStyleSheet("""
            color: #17243A;
            font-size: 18px;
            font-weight: bold;
        """)

        layout.addWidget(tablo_baslik)

        self.arac_tablosu = QTableWidget()

        self.tablo_ayarla(
            self.arac_tablosu,
            4,
            [
                "Plaka",
                "Marka / Model",
                "Araç Türü",
                "Araç Durumu"
            ]
        )

        layout.addWidget(self.arac_tablosu)

        sil_butonu = QPushButton("Seçili Aracı Sil")
        sil_butonu.setMinimumHeight(40)
        sil_butonu.setStyleSheet("""
            QPushButton {
                background-color: #C0392B;
                color: white;
                border: none;
                border-radius: 6px;
                font-weight: bold;
            }
        """)

        sil_butonu.clicked.connect(self.arac_sil)
        layout.addWidget(sil_butonu)

        self.sayfalar.addWidget(sayfa)

    # ARAÇ EKLEME
    def arac_ekle(self):

        plaka = self.plaka_input.text().strip().upper()
        marka = self.marka_input.text().strip()
        tur = self.arac_turu_combo.currentText()
        durum = self.arac_durum_combo.currentText()

        if not plaka or not marka:
            QMessageBox.warning(
                self,
                "Eksik Bilgi",
                "Lütfen plaka ve marka bilgilerini girin."
            )
            return

        for satir in range(self.arac_tablosu.rowCount()):

            mevcut = self.arac_tablosu.item(satir, 0)

            if mevcut and mevcut.text() == plaka:
                QMessageBox.warning(
                    self,
                    "Hata",
                    "Bu plaka zaten kayıtlı."
                )
                return

        self.tabloya_ekle(
            self.arac_tablosu,
            [plaka, marka, tur, durum]
        )

        self.plaka_input.clear()
        self.marka_input.clear()
        self.arac_turu_combo.setCurrentIndex(0)
        self.arac_durum_combo.setCurrentIndex(0)

        QMessageBox.information(
            self,
            "Başarılı",
            "Araç arayüze eklendi."
        )

    # ARAÇ SİLME
    def arac_sil(self):

        satir = self.arac_tablosu.currentRow()

        if satir < 0:
            QMessageBox.warning(
                self,
                "Uyarı",
                "Lütfen bir araç seçin."
            )
            return

        self.arac_tablosu.removeRow(satir)

        QMessageBox.information(
            self,
            "Başarılı",
            "Araç arayüzden silindi."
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
            ("Dağıtımda", "#E67E22"),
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

        tablo_baslik = QLabel("Gönderi Durum Raporu")
        tablo_baslik.setStyleSheet("""
            color: #17243A;
            font-size: 19px;
            font-weight: bold;
        """)

        layout.addWidget(tablo_baslik)

        self.rapor_tablosu = QTableWidget()

        self.tablo_ayarla(
            self.rapor_tablosu,
            2,
            ["Gönderi Durumu", "Gönderi Sayısı"]
        )

        layout.addWidget(self.rapor_tablosu)

        yenile_butonu = QPushButton("Raporları Yenile")
        yenile_butonu.setMinimumHeight(40)
        yenile_butonu.setStyleSheet("""
            QPushButton {
                background-color: #2980B9;
                color: white;
                border: none;
                border-radius: 6px;
                font-weight: bold;
            }
        """)

        yenile_butonu.clicked.connect(self.raporlari_guncelle)
        layout.addWidget(yenile_butonu)

        layout.addStretch()

        self.sayfalar.addWidget(sayfa)

        self.raporlari_guncelle()

    # RAPORLARI GÜNCELLEME
    def raporlari_guncelle(self):

        toplam = self.gonderi_tablosu.rowCount()
        teslim = 0
        dagitim = 0

        durum_sayilari = {
            "Hazırlanıyor": 0,
            "Yolda": 0,
            "Dağıtımda": 0,
            "Teslim Edildi": 0,
            "Beklemede": 0
        }

        for satir in range(self.gonderi_tablosu.rowCount()):

            durum_item = self.gonderi_tablosu.item(satir, 4)

            if durum_item is None:
                continue

            durum = durum_item.text()

            if durum in durum_sayilari:
                durum_sayilari[durum] += 1

            if durum == "Teslim Edildi":
                teslim += 1

            if durum == "Dağıtımda":
                dagitim += 1

        kurye_sayisi = self.kurye_tablosu.rowCount()

        self.rapor_etiketleri[0].setText(str(toplam))
        self.rapor_etiketleri[1].setText(str(teslim))
        self.rapor_etiketleri[2].setText(str(dagitim))
        self.rapor_etiketleri[3].setText(str(kurye_sayisi))

        self.rapor_tablosu.setRowCount(0)

        for durum, sayi in durum_sayilari.items():

            self.tabloya_ekle(
                self.rapor_tablosu,
                [durum, sayi]
            )

    # SAYFA DEĞİŞTİRME
    def sayfa_degistir(self, index):

        self.sayfalar.setCurrentIndex(index)

        if index == 6:
            self.raporlari_guncelle()



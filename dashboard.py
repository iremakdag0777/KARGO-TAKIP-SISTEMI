
from PySide6.QtWidgets import (
    QWidget, QHBoxLayout, QVBoxLayout,
    QLabel, QFrame, QPushButton,
    QStackedWidget, QLineEdit,
    QTableWidget, QTableWidgetItem,
    QMessageBox, QAbstractItemView,
    QComboBox
)
from PySide6.QtCore import Qt


class Dashboard(QWidget):

    def __init__(self):
        super().__init__()
        self.arayuzu_olustur()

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

        # DİĞER SAYFALAR
        for isim in ["Kuryeler", "Araçlar", "Raporlar"]:

            yeni_sayfa = QWidget()
            yeni_layout = QVBoxLayout(yeni_sayfa)

            yeni_baslik = QLabel(isim)
            yeni_baslik.setStyleSheet("""
                color: #17243A;
                font-size: 26px;
                font-weight: bold;
            """)

            yeni_layout.addWidget(yeni_baslik)
            yeni_layout.addStretch()

            self.sayfalar.addWidget(yeni_sayfa)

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

    # ANA SAYFA
    def ana_sayfa_olustur(self):

        sayfa = QWidget()
        layout = QVBoxLayout(sayfa)

        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        baslik = QLabel("Ana Sayfa")
        baslik.setStyleSheet("""
            color: #17243A;
            font-size: 26px;
            font-weight: bold;
        """)

        aciklama = QLabel(
            "Kargo yönetim paneline hoş geldiniz."
        )

        aciklama.setStyleSheet("""
            color: #666666;
            font-size: 14px;
        """)

        layout.addWidget(baslik)
        layout.addWidget(aciklama)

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

        baslik = QLabel("Müşteri Yönetimi")
        baslik.setStyleSheet("""
            color: #17243A;
            font-size: 26px;
            font-weight: bold;
        """)

        aciklama = QLabel(
            "Müşteri bilgilerini ekleyebilir ve yönetebilirsiniz."
        )

        layout.addWidget(baslik)
        layout.addWidget(aciklama)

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

        alanlar = [
            self.ad_input,
            self.telefon_input,
            self.email_input,
            self.adres_input
        ]

        for alan in alanlar:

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
        self.musteri_tablosu.setColumnCount(4)

        self.musteri_tablosu.setHorizontalHeaderLabels([
            "Ad Soyad", "Telefon", "E-posta", "Adres"
        ])

        self.musteri_tablosu.horizontalHeader().setStretchLastSection(True)

        self.musteri_tablosu.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )

        self.musteri_tablosu.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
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

    # MÜŞTERİ EKLEME
    def musteri_ekle(self):

        ad = self.ad_input.text()
        telefon = self.telefon_input.text()
        email = self.email_input.text()
        adres = self.adres_input.text()

        if not ad or not telefon or not email or not adres:

            QMessageBox.warning(
                self, "Eksik Bilgi",
                "Lütfen bütün alanları doldurun."
            )
            return

        satir = self.musteri_tablosu.rowCount()
        self.musteri_tablosu.insertRow(satir)

        bilgiler = [ad, telefon, email, adres]

        for sutun, bilgi in enumerate(bilgiler):

            self.musteri_tablosu.setItem(
                satir, sutun, QTableWidgetItem(bilgi)
            )

        self.ad_input.clear()
        self.telefon_input.clear()
        self.email_input.clear()
        self.adres_input.clear()

        QMessageBox.information(
            self, "Başarılı",
            "Müşteri başarıyla eklendi."
        )

    # MÜŞTERİ SİLME
    def musteri_sil(self):

        satir = self.musteri_tablosu.currentRow()

        if satir < 0:

            QMessageBox.warning(
                self, "Uyarı",
                "Lütfen bir müşteri seçin."
            )
            return

        self.musteri_tablosu.removeRow(satir)

        QMessageBox.information(
            self, "Başarılı",
            "Müşteri silindi."
        )

    # GÖNDERİLER SAYFASI
    def gonderiler_sayfasi_olustur(self):

        sayfa = QWidget()
        layout = QVBoxLayout(sayfa)

        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(15)

        baslik = QLabel("Gönderi Yönetimi")
        baslik.setStyleSheet("""
            color: #17243A;
            font-size: 26px;
            font-weight: bold;
        """)

        aciklama = QLabel(
            "Yeni gönderi oluşturabilir ve gönderileri yönetebilirsiniz."
        )

        layout.addWidget(baslik)
        layout.addWidget(aciklama)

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

        alanlar = [
            self.takip_input,
            self.gonderici_input,
            self.alici_input,
            self.teslimat_input,
            self.durum_combo
        ]

        for alan in alanlar:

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
        self.gonderi_tablosu.setColumnCount(5)

        self.gonderi_tablosu.setHorizontalHeaderLabels([
            "Takip No",
            "Gönderici",
            "Alıcı",
            "Teslimat Adresi",
            "Gönderi Durumu"
        ])

        self.gonderi_tablosu.horizontalHeader().setStretchLastSection(True)

        self.gonderi_tablosu.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )

        self.gonderi_tablosu.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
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

        takip = self.takip_input.text()
        gonderici = self.gonderici_input.text()
        alici = self.alici_input.text()
        adres = self.teslimat_input.text()
        durum = self.durum_combo.currentText()

        if not takip or not gonderici or not alici or not adres:

            QMessageBox.warning(
                self, "Eksik Bilgi",
                "Lütfen bütün alanları doldurun."
            )
            return

        for satir in range(self.gonderi_tablosu.rowCount()):

            mevcut_takip = self.gonderi_tablosu.item(satir, 0).text()

            if mevcut_takip == takip:

                QMessageBox.warning(
                    self, "Hata",
                    "Bu takip numarası zaten kayıtlı."
                )
                return

        satir = self.gonderi_tablosu.rowCount()
        self.gonderi_tablosu.insertRow(satir)

        bilgiler = [takip, gonderici, alici, adres, durum]

        for sutun, bilgi in enumerate(bilgiler):

            self.gonderi_tablosu.setItem(
                satir, sutun, QTableWidgetItem(bilgi)
            )

        self.takip_input.clear()
        self.gonderici_input.clear()
        self.alici_input.clear()
        self.teslimat_input.clear()

        self.durum_combo.setCurrentIndex(0)

        QMessageBox.information(
            self, "Başarılı",
            "Gönderi başarıyla oluşturuldu."
        )

    # GÖNDERİ SİLME
    def gonderi_sil(self):

        satir = self.gonderi_tablosu.currentRow()

        if satir < 0:

            QMessageBox.warning(
                self, "Uyarı",
                "Lütfen bir gönderi seçin."
            )
            return

        self.gonderi_tablosu.removeRow(satir)

        QMessageBox.information(
            self, "Başarılı",
            "Gönderi silindi."
        )

    # KARGO TAKİP SAYFASI
    def kargo_takip_sayfasi_olustur(self):

        sayfa = QWidget()
        layout = QVBoxLayout(sayfa)

        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        baslik = QLabel("Kargo Takip")
        baslik.setStyleSheet("""
            color: #17243A;
            font-size: 26px;
            font-weight: bold;
        """)

        aciklama = QLabel(
            "Takip numarası ile gönderinizin durumunu sorgulayabilirsiniz."
        )

        aciklama.setStyleSheet("""
            color: #666666;
            font-size: 14px;
        """)

        layout.addWidget(baslik)
        layout.addWidget(aciklama)

        # ARAMA ALANI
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

        self.arama_input.setStyleSheet("""
            QLineEdit {
                border: 1px solid #CCCCCC;
                border-radius: 6px;
                padding: 10px;
                font-size: 14px;
            }
        """)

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

        # SONUÇ ALANI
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

        self.sonuc_durum.setStyleSheet("""
            color: #2980B9;
            font-size: 17px;
            font-weight: bold;
        """)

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

            mevcut_takip = self.gonderi_tablosu.item(satir, 0).text()

            if mevcut_takip == takip:

                self.sonuc_takip.setText(
                    "Takip No: " + mevcut_takip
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

    # SAYFA DEĞİŞTİRME
    def sayfa_degistir(self, index):

        self.sayfalar.setCurrentIndex(index)


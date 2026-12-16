
from PySide6.QtWidgets import (
    QWidget, QHBoxLayout, QVBoxLayout,
    QLabel, QFrame, QPushButton,
    QStackedWidget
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
                lambda checked=False, i=index: self.sayfa_degistir(i)
            )

            menu_layout.addWidget(buton)

        menu_layout.addStretch()

        ana_layout.addWidget(sol_menu)
        ana_layout.addWidget(self.sayfalar)

    def ana_sayfa_olustur(self):

        sayfa = QWidget()
        layout = QVBoxLayout(sayfa)

        baslik = QLabel("Ana Sayfa")
        baslik.setStyleSheet("""
            color: #17243A;
            font-size: 26px;
            font-weight: bold;
        """)

        aciklama = QLabel("Kargo yönetim paneline hoş geldiniz.")
        
        layout.addWidget(baslik)
        layout.addWidget(aciklama)
        layout.addStretch()

        self.sayfalar.addWidget(sayfa)

        # Diğer sayfalar için şimdilik boş alanlar
        for isim in [
            "Müşteriler",
            "Gönderiler",
            "Kargo Takip",
            "Kuryeler",
            "Araçlar",
            "Raporlar"
        ]:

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

    def sayfa_degistir(self, index):

        self.sayfalar.setCurrentIndex(index)

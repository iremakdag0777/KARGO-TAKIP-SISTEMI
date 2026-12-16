
import sys

from PySide6.QtWidgets import QApplication, QMainWindow

from ui.dashboard import Dashboard


class AnaPencere(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Kargo Takip Sistemi")
        self.setMinimumSize(1100, 700)

        self.dashboard = Dashboard()

        self.setCentralWidget(self.dashboard)


uygulama = QApplication(sys.argv)

pencere = AnaPencere()
pencere.show()

sys.exit(uygulama.exec())

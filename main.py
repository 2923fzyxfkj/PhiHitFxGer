import sys
from PyQt6.QtWidgets import QApplication

from src.ui.main_window import HitFXGenerator


def main():
    app = QApplication(sys.argv)
    window = HitFXGenerator()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
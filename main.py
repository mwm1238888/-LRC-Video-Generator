# main.py
import sys
from PySide6.QtWidgets import QApplication
from main_ui import MainWindow
from logger import log_event

if __name__ == '__main__':
    log_event(f"应用启动 Python {sys.version}")
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
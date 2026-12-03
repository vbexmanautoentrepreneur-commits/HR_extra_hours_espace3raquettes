import sys

from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import QApplication
from ui.main_window import MainWindow
from database.db import engine
from database.models import Base
from pathlib import Path
from services.backup_service import BackupService



def main():
    Base.metadata.create_all(bind=engine)
    app = QApplication(sys.argv)
    BASE_DIR = Path(__file__).resolve().parent
    icon_path = BASE_DIR / "ui" / "icons" / "app.png"
    app.setWindowIcon(QIcon(str(icon_path)))
    app.setStyleSheet("""
    /* Fenêtre principale */
    QMainWindow,
    QWidget { background-color: #F5F7FA; color: #2C3E50; font-family: "Segoe UI"; font-size: 12px; }
    /* Boutons */
    QPushButton { background-color: #0078D4; color: white; border: none; border-radius: 6px; padding: 8px 15px; font-weight: 600; }
    QPushButton:hover { background-color: #106EBE; }
    QPushButton:pressed { background-color: #005A9E; }
    /* Champs */
    QLineEdit,
    QComboBox,
    QLineEdit:focus, QComboBox:focus, QDateEdit:focus,
    /* Menu gauche */
    QListWidget { background-color: white; border-right: 1px solid #E5E7EB; outline: none; font-size: 13px; }
    QListWidget::item { padding: 12px; }
    QListWidget::item:hover { background-color: #EEF6FC; }
    QListWidget::item:selected { background-color: #DCEEFF; color: #0078D4; font-weight: bold; }
    /* Tables */
    QTableWidget { background-color: white; gridline-color: #E5E7EB; border: 1px solid #E5E7EB; 
                   alternate-background-color: #F8FAFC; selection-background-color: #DCEEFF; selection-color: #2C3E50; }
    QHeaderView::section { background-color: #EFF3F8; color: #2C3E50; font-weight: bold; padding: 8px;
                          border: none; border-bottom: 1px solid #D0D7DE; }
    /* Scrollbars */
    QScrollBar:vertical { background: transparent; width: 10px; }
    QScrollBar::handle:vertical { background: #B8C2CC; border-radius: 5px; }
    QScrollBar::handle:vertical:hover { background: #94A3B8; }
    QScrollBar:horizontal { background: transparent; height: 10px; }
    QScrollBar::handle:horizontal { background: #B8C2CC; border-radius: 5px; }
    /* Dialogues */
    QDialog { background-color: white; }
    /* Labels */
    QLabel { color: #2C3E50; }
    /* GroupBox */
    QGroupBox { background-color: white; border: 1px solid #E5E7EB; border-radius: 8px; 
                margin-top: 10px; padding-top: 15px; font-weight: bold;
    }
    QGroupBox::title { subcontrol-origin: margin; left: 10px; }
    /* Tooltips */
    QToolTip { background-color: white; color: #2C3E50; border: 1px solid #0078D4; }
    QFrame#kpiCard { background-color: white; border: 1px solid #E5E7EB; border-radius: 12px; padding: 15px; }
    QFrame#kpiCard:hover { border: 1px solid #0078D4; }
    """)

    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    BackupService.create_backup()
    BackupService.cleanup()
    main()
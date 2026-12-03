from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QListWidget, QFileDialog, QMessageBox)

class BackupsPage(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        self.btn_backup = QPushButton("💾 Sauvegarder")
        self.btn_restore = QPushButton("🔄 Restaurer")
        self.list_backups = QListWidget()
        layout.addWidget(self.btn_backup)
        layout.addWidget(self.btn_restore)
        layout.addWidget(self.list_backups)
        self.load_backups()
        self.btn_backup.clicked.connect(self.create_backup)
        self.btn_restore.clicked.connect(self.restore_backup)
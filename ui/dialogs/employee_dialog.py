from PyQt6.QtWidgets import (QDialog, QFormLayout, QLineEdit, QDoubleSpinBox, QPushButton, QVBoxLayout, QHBoxLayout)


class EmployeeDialog(QDialog):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("👤 Employé")
        self.resize(650, 350)
        self.setMinimumSize(650, 350)
        self.nom = QLineEdit()
        self.prenom = QLineEdit()
        self.heures = QDoubleSpinBox()
        self.heures.setRange(1, 50)
        self.heures.setValue(35)
        self.heures.setSuffix(" h")
        form = QFormLayout()
        form.addRow("Nom :", self.nom)
        form.addRow("Prénom :", self.prenom)
        form.addRow("Contrat hebdo :", self.heures)
        self.btn_save = QPushButton("💾 Enregistrer")
        self.btn_save.setObjectName("saveButton")
        self.btn_cancel = QPushButton("❌ Annuler")
        self.btn_cancel.setObjectName("cancelButton")
        self.btn_save.clicked.connect(self.accept)
        self.btn_cancel.clicked.connect(self.reject)
        buttons = QHBoxLayout()
        buttons.addStretch()
        buttons.addWidget(self.btn_save)
        buttons.addWidget(self.btn_cancel)
        layout = QVBoxLayout()
        layout.addLayout(form)
        layout.addStretch()
        layout.addLayout(buttons)
        self.setLayout(layout)
        self.setStyleSheet("""
                            QDialog { background-color: #f5f7fa; }
                            QLabel { font-size: 12pt; font-weight: bold; color: #2c3e50; }
                            QLineEdit,
                            QDoubleSpinBox { min-height: 42px; font-size: 12pt; padding-left: 8px; 
                                            border: 1px solid #ced4da; border-radius: 6px; background-color: white; }
                            QLineEdit:focus,
                            QDoubleSpinBox:focus { border: 2px solid #0078D4; }
                            QDoubleSpinBox::up-button,
                            QDoubleSpinBox::down-button { width: 30px; }
                            QPushButton { min-height: 45px; font-size: 12pt; font-weight: bold; border: none; border-radius: 8px; padding: 8px 15px; }
                            QPushButton#saveButton { background-color: #28a745; color: white; }
                            QPushButton#saveButton:hover { background-color: #218838; }
                            QPushButton#cancelButton { background-color: #dc3545; color: white; }
                            QPushButton#cancelButton:hover { background-color: #c82333; }
                        """)

    def get_data(self):

        return {
            "nom": self.nom.text().strip(),
            "prenom": self.prenom.text().strip(),
            "heures": self.heures.value()
        }
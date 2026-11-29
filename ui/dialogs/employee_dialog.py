from PyQt6.QtWidgets import (
    QDialog,
    QFormLayout,
    QLineEdit,
    QDoubleSpinBox,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout
)


class EmployeeDialog(QDialog):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowTitle("Employé")
        self.resize(400, 200)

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

        self.btn_save = QPushButton("Enregistrer")
        self.btn_cancel = QPushButton("Annuler")

        self.btn_save.clicked.connect(self.accept)
        self.btn_cancel.clicked.connect(self.reject)

        buttons = QHBoxLayout()
        buttons.addWidget(self.btn_save)
        buttons.addWidget(self.btn_cancel)

        layout = QVBoxLayout()
        layout.addLayout(form)
        layout.addLayout(buttons)

        self.setLayout(layout)

    def get_data(self):

        return {
            "nom": self.nom.text().strip(),
            "prenom": self.prenom.text().strip(),
            "heures": self.heures.value()
        }
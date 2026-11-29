from PyQt6.QtWidgets import (
    QDialog,
    QFormLayout,
    QComboBox,
    QSpinBox,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QDateEdit,
    QTimeEdit
)

from PyQt6.QtCore import QDate, QTime


class TimesheetDialog(QDialog):

    def __init__(self, employees=None, parent=None):
        super().__init__(parent)

        self.setWindowTitle("Saisie des heures")
        self.resize(500, 250)

        self.employee = QComboBox()

        if employees:
            for emp in employees:
                self.employee.addItem(
                    f"{emp.prenom} {emp.nom}",
                    emp.id
                )

        self.date_jour = QDateEdit()
        self.date_jour.setCalendarPopup(True)
        self.date_jour.setDate(QDate.currentDate())

        self.heure_debut = QTimeEdit()
        self.heure_debut.setTime(QTime(9, 0))

        self.heure_fin = QTimeEdit()
        self.heure_fin.setTime(QTime(18, 0))

        self.pause = QSpinBox()
        self.pause.setRange(0, 180)
        self.pause.setValue(60)
        self.pause.setSuffix(" min")

        form = QFormLayout()

        form.addRow("Employé :", self.employee)
        form.addRow("Date :", self.date_jour)
        form.addRow("Début :", self.heure_debut)
        form.addRow("Fin :", self.heure_fin)
        form.addRow("Pause :", self.pause)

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
            "employee_id": self.employee.currentData(),
            "date_jour": self.date_jour.date().toPyDate(),
            "heure_debut": self.heure_debut.time().toPyTime(),
            "heure_fin": self.heure_fin.time().toPyTime(),
            "pause_minutes": self.pause.value()
        }
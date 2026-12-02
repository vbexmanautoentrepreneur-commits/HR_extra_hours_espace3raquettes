from PyQt6.QtWidgets import (
    QDialog,
    QFormLayout,
    QComboBox,
    QSpinBox,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QDateEdit,
    QTimeEdit, QLabel
)

from PyQt6.QtCore import QDate, QTime


class TimesheetDialog(QDialog):

    def __init__(self, employees=None, parent=None):
        super().__init__(parent)

        self.setWindowTitle("⏱️ Saisie des heures")
        self.resize(650, 400)
        self.setMinimumSize(650, 400)
        self.setStyleSheet("""
            QDialog { background-color: #f5f7fa; }
            QLabel { font-size: 12pt; font-weight: bold; color: #2c3e50; }
            QPushButton { min-height: 42px; font-size: 12pt; font-weight: bold; border-radius: 8px; padding: 8px 15px; }
            QPushButton#saveButton { background-color: #28a745; color: white; border: none; }
            QPushButton#saveButton:hover { background-color: #218838; }
            QPushButton#cancelButton { background-color: #dc3545; color: white; border: none; }
            QPushButton#cancelButton:hover { background-color: #c82333; }
            QTimeEdit{ min-height: 40px; font-size: 11pt; padding-left: 8px;background-color: white; }
            QSpinBox { min-height: 40px; font-size: 11pt;padding-left: 8px;background-color: white; }
            QDateEdit{ min-height: 40px; font-size: 11pt;padding-left: 8px;background-color: white; }
            QTimeEdit{ min-height: 40px; font-size: 11pt;padding-left: 8px;background-color: white; }
            QComboBox{ min-height: 40px; font-size: 11pt;padding-left: 8px;background-color: white; }
            QTimeEdit::up-button,
            QTimeEdit::down-button { width: 30px; height: 20px; } 
            QComboBox QAbstractItemView { font-size: 12pt; min-height: 35px; selection-background-color: #0078D4; }
        """)

        title = QLabel("Saisie d'un pointage")
        title.setStyleSheet("""
            QLabel { font-size: 16pt; font-weight: bold; color: #0078D4; padding-bottom: 10px; }
        """)
        self.employee = QComboBox()

        if employees:
            for emp in employees:
                self.employee.addItem(f"{emp.prenom} {emp.nom}", emp.id)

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
        form.setVerticalSpacing(15)
        form.setHorizontalSpacing(20)
        form.addRow("Employé :", self.employee)
        form.addRow("Date :", self.date_jour)
        form.addRow("Début :", self.heure_debut)
        form.addRow("Fin :", self.heure_fin)
        form.addRow("Pause :", self.pause)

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
        layout.setSpacing(20)

        layout.addWidget(title)
        layout.addLayout(form)
        layout.addStretch()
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

    def load_data(self, timesheet):

        index = self.employee.findData(
            timesheet.employee_id
        )

        if index >= 0:
            self.employee.setCurrentIndex(index)

        self.date_jour.setDate(
            QDate(
                timesheet.date_jour.year,
                timesheet.date_jour.month,
                timesheet.date_jour.day
            )
        )

        self.heure_debut.setTime(
            QTime(
                timesheet.heure_debut.hour,
                timesheet.heure_debut.minute
            )
        )

        self.heure_fin.setTime(
            QTime(
                timesheet.heure_fin.hour,
                timesheet.heure_fin.minute
            )
        )

        self.pause.setValue(
            timesheet.pause_minutes
        )
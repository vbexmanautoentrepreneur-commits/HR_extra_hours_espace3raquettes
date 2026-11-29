from PyQt6.QtWidgets import (
    QDialog,
    QFormLayout,
    QComboBox,
    QSpinBox,
    QDoubleSpinBox,
    QPushButton,
    QVBoxLayout, QLabel
)


class OvertimeDialog(QDialog):

    def __init__(self, employees, parent=None):

        super().__init__(parent)

        self.setWindowTitle("Ajout heures supplémentaires")

        self.employee = QComboBox()
        self.employees = employees

        for emp in employees:

            self.employee.addItem(
                f"{emp.prenom} {emp.nom}",
                emp.id
            )

        self.annee = QSpinBox()
        self.annee.setRange(2020, 2035)
        self.annee.setValue(2026)

        self.semaine = QSpinBox()
        self.semaine.setRange(1, 53)

        self.heures_realisees = QDoubleSpinBox()
        self.heures_realisees.setRange(0, 80)

        form = QFormLayout()

        form.addRow("Employé", self.employee)
        form.addRow("Année", self.annee)
        form.addRow("Semaine", self.semaine)
        self.lbl_contrat = QLabel("0 h")

        form.addRow(
            "Contrat hebdo",
            self.lbl_contrat
        )
        form.addRow(
            "Heures réalisées",
            self.heures_realisees
        )

        self.btn_save = QPushButton(
            "Enregistrer"
        )

        self.btn_save.clicked.connect(
            self.accept
        )
        self.employee.currentIndexChanged.connect(
            self.update_contract
        )
        layout = QVBoxLayout()
        layout.addLayout(form)
        layout.addWidget(self.btn_save)
        self.update_contract()
        self.setLayout(layout)

    def update_contract(self):

        emp = self.employees[
            self.employee.currentIndex()
        ]

        heures = 0

        if emp.contracts:
            heures = emp.contracts[0].heures_semaine

        self.lbl_contrat.setText(
            f"{heures} h"
        )

    def get_data(self):
        emp = self.employees[self.employee.currentIndex()]
        heures_contrat = 0
        if emp.contracts:
            heures_contrat = (emp.contracts[0].heures_semaine)

        return {
            "employee_id": emp.id,
            "annee": self.annee.value(),
            "semaine": self.semaine.value(),
            "heures_contractuelles": heures_contrat,
            "heures_realisees": self.heures_realisees.value()
        }
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QTableWidget, QTableWidgetItem, QLabel, QMessageBox)
from services.employee_service import EmployeeService
from services.overtime_service import OvertimeService
from ui.dialogs.overtime_dialog import OvertimeDialog
from PyQt6.QtWidgets import QHeaderView

class OvertimePage(QWidget):

    def __init__(self, dashboard_page=None):

        super().__init__()
        self.dashboard_page = dashboard_page
        self.employee_service = EmployeeService()
        self.overtime_service = OvertimeService()
        layout = QVBoxLayout()
        self.title = QLabel("<h2>Gestion des heures supplémentaires</h2>")
        self.btn_add = QPushButton("Ajouter des heures supplémentaires")
        self.btn_refresh = QPushButton("Actualiser")
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["Employé", "Année", "Semaine", "Contrat", "Réalisé", "Heures supp."])
        self.btn_add.clicked.connect(self.add_overtime)
        self.btn_refresh.clicked.connect(self.load_data)
        layout.addWidget(self.title)
        layout.addWidget(self.btn_add)
        layout.addWidget(self.btn_refresh)
        layout.addWidget(self.table)
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.setLayout(layout)
        self.load_data()

    def load_data(self):
        try:
            overtimes = self.overtime_service.get_all()
            self.table.setRowCount(len(overtimes))
            for row, overtime in enumerate(overtimes):
                employee_name = "Inconnu"
                if overtime.employee:
                    employee_name = f"{overtime.employee.prenom} {overtime.employee.nom}"
                self.table.setItem(row, 0, self.create_centered_item(employee_name))
                self.table.setItem(row, 1, self.create_centered_item(str(overtime.annee)))
                self.table.setItem(row, 2, self.create_centered_item(str(overtime.semaine)))
                self.table.setItem(row, 3, self.create_centered_item(f"{overtime.heures_contractuelles:.2f}"))
                self.table.setItem(row, 4, self.create_centered_item(f"{overtime.heures_realisees:.2f}"))
                self.table.setItem(row, 5, self.create_centered_item(f"{overtime.heures_supplementaires:.2f}"))
            self.table.resizeColumnsToContents()

        except Exception as e:
            QMessageBox.critical(self, "Erreur", str(e))

    def create_centered_item(self, value):
        item = QTableWidgetItem(str(value))
        item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
        return item


    def add_overtime(self):

        try:
            employees = self.employee_service.get_all()
            if len(employees) == 0:
                QMessageBox.warning(self, "Information", "Aucun employé enregistré.")
                return
            dialog = OvertimeDialog(employees)
            if dialog.exec():
                data = dialog.get_data()
                self.overtime_service.add_overtime(
                    employee_id=data["employee_id"],
                    annee=data["annee"],
                    semaine=data["semaine"],
                    heures_contractuelles=data["heures_contractuelles"],
                    heures_realisees=data["heures_realisees"]
                )
                self.load_data()
            if self.dashboard_page:
                self.dashboard_page.refresh()
        except Exception as e:

            QMessageBox.critical(self, "Erreur", str(e))
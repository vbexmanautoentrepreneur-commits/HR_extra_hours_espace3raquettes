from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QTableWidget, QTableWidgetItem, QMessageBox)
from ui.dialogs.employee_dialog import EmployeeDialog
from services.employee_service import EmployeeService
from PyQt6.QtWidgets import QHeaderView

class EmployeesPage(QWidget):

    def __init__(self, dashboard_page=None):

        super().__init__()
        self.dashboard_page = dashboard_page
        self.service = EmployeeService()
        layout = QVBoxLayout(self)
        self.btn_add = QPushButton("Ajouter")
        self.btn_add.clicked.connect(self.add_employee)
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Id", "Nom", "Prénom", "Contrat"])
        layout.addWidget(self.btn_add)
        layout.addWidget(self.table)
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.load_data()
        if self.dashboard_page: self.dashboard_page.refresh()


    def load_data(self):
        employees = self.service.get_all()
        self.table.setRowCount(len(employees))
        for row, employee in enumerate(employees):
            self.table.setItem(row, 0, self.create_centered_item(str(employee.id)))
            self.table.setItem(row, 1, self.create_centered_item(employee.nom))
            self.table.setItem(row, 2, self.create_centered_item(employee.prenom))
            contrat = employee.contracts[0].heures_semaine \
                if employee.contracts else 0
            self.table.setItem(row, 3, self.create_centered_item(str(contrat)))

    def create_centered_item(self, value):
        item = QTableWidgetItem(str(value))
        item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
        return item


    def add_employee(self):
        dialog = EmployeeDialog()
        if dialog.exec():
            try:
                self.service.create_employee(nom=dialog.nom.text(), prenom=dialog.prenom.text(), heures_semaine=dialog.heures.value())
                self.load_data()
                if self.dashboard_page: self.dashboard_page.refresh()
            except Exception as e:
                QMessageBox.critical(self, "Erreur", str(e))
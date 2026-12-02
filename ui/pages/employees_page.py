from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QTableWidget, QTableWidgetItem, QMessageBox,
                             QHBoxLayout)
from ui.dialogs.employee_dialog import EmployeeDialog
from services.employee_service import EmployeeService
from PyQt6.QtWidgets import QHeaderView
from PyQt6.QtWidgets import QMessageBox



class EmployeesPage(QWidget):

    def __init__(self, dashboard_page=None):

        super().__init__()
        self.dashboard_page = dashboard_page
        self.employee_service = EmployeeService()
        layout = QVBoxLayout(self)
        buttons_layout = QHBoxLayout()
        self.btn_add = QPushButton("➕ Ajouter")
        self.btn_delete = QPushButton("🗑 Supprimer")
        self.btn_add.clicked.connect(self.add_employee)
        self.btn_delete.clicked.connect(self.delete_employee)
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Id", "Nom", "Prénom", "Contrat"])
        buttons_layout.addWidget(self.btn_add)
        buttons_layout.addWidget(self.btn_delete)
        layout.addLayout(buttons_layout)
        layout.addWidget(self.table)
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.load_data()
        self.refresh()
        if self.dashboard_page: self.dashboard_page.refresh()
        self.mystyle()

    def mystyle(self):
        self.btn_add.setStyleSheet(""" QPushButton { background-color: #28a745; color: white; border: none;
                                                     border-radius: 8px; padding: 8px 15px; font-size: 12pt; 
                                                     font-weight: bold; min-height: 35px; }
                                        QPushButton:hover { background-color: #218838; }
                                        QPushButton:pressed { background-color: #1e7e34; }
                                    """)

        self.btn_delete.setStyleSheet(""" QPushButton { background-color: #dc3545; color: white; border: none;
                                                        border-radius: 8px; padding: 8px 15px; font-size: 12pt; 
                                                        font-weight: bold; min-height: 35px; }
                                            QPushButton:hover { background-color: #c82333; }
                                            QPushButton:pressed { background-color: #bd2130; }
                                        """)

    def load_data(self):
        employees = self.employee_service.get_all()
        self.table.setRowCount(len(employees))
        for row, employee in enumerate(employees):
            self.table.setItem(row, 0, self.create_centered_item(str(employee.id)))
            self.table.setItem(row, 1, self.create_centered_item(employee.nom))
            self.table.setItem(row, 2, self.create_centered_item(employee.prenom))
            contrat = employee.contracts[0].heures_semaine if employee.contracts else 0
            self.table.setItem(row, 3, self.create_centered_item(str(contrat)))

    def refresh(self):

        employees = self.employee_service.get_all()
        self.table.setRowCount(len(employees))
        for row, emp in enumerate(employees):
            contrat = (emp.contracts[0].heures_semaine if emp.contracts else 0)
            self.table.setItem(row, 0, self.create_centered_item(str(emp.id)))
            self.table.setItem(row, 1, self.create_centered_item(emp.nom))
            self.table.setItem(row, 2, self.create_centered_item(emp.prenom))
            self.table.setItem(row, 3, self.create_centered_item(f"{contrat} h"))


    def create_centered_item(self, value):
        item = QTableWidgetItem(str(value))
        item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
        return item


    def add_employee(self):
        dialog = EmployeeDialog()
        if dialog.exec():
            try:
                self.employee_service.create_employee(nom=dialog.nom.text(), prenom=dialog.prenom.text(), heures_semaine=dialog.heures.value())
                self.load_data()
                if self.dashboard_page:
                    self.window().data_changed.emit()
                    self.dashboard_page.refresh()
            except Exception as e:
                QMessageBox.critical(self, "Erreur", str(e))


    def delete_employee(self):

        row = self.table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Suppression", "Veuillez sélectionner un employé.")
            return

        employee_id = int(self.table.item(row, 0).text())
        reply = QMessageBox.question(self, "Confirmation", "Supprimer cet employé et toutes ses données ?",
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)

        if reply == QMessageBox.StandardButton.Yes:
            self.employee_service.delete_employee(employee_id)
            self.refresh()
            self.window().data_changed.emit()

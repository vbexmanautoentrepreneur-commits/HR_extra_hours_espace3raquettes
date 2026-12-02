from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QTableWidget, QTableWidgetItem, QLabel, QMessageBox,
                             QFileDialog)
from services.employee_service import EmployeeService
from services.overtime_service import OvertimeService
from ui.dialogs.overtime_dialog import OvertimeDialog
from PyQt6.QtWidgets import QHeaderView

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.styles import PatternFill
from datetime import datetime


class OvertimePage(QWidget):

    def __init__(self, dashboard_page=None):

        super().__init__()
        self.dashboard_page = dashboard_page
        self.employee_service = EmployeeService()
        self.overtime_service = OvertimeService()
        layout = QVBoxLayout()
        self.title = QLabel("<h2>Gestion des heures supplémentaires</h2>")
        # self.btn_add = QPushButton("Ajouter des heures supplémentaires")
        # self.btn_refresh = QPushButton("Actualiser")
        self.btn_export = QPushButton("📊 Export Excel")
        self.btn_export.clicked.connect(self.export_excel)
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["Employé", "Année", "Semaine", "Contrat", "Réalisé", "Heures supp."])
        # self.btn_add.clicked.connect(self.add_overtime)
        # self.btn_refresh.clicked.connect(self.load_data)
        layout.addWidget(self.title)
        layout.addWidget(self.btn_export)
        # layout.addWidget(self.btn_refresh)
        layout.addWidget(self.table)
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.setLayout(layout)
        self.load_data()
        self.mystyle()

    def mystyle(self):
        self.btn_export.setStyleSheet("""
            QPushButton { background-color: #198754; color: white; border: none; border-radius: 8px; 
            padding: 8px 15px; font-size: 12pt; font-weight: bold; min-height: 35px; }
            QPushButton:hover { background-color: #157347; }
            QPushButton:pressed { background-color: #146c43; }
        """)

    def add_overtime(self):

        try:
            employees = self.employee_service.get_all()
            if len(employees) == 0:
                QMessageBox.warning(self, "Information", "Aucun employé enregistré.")
                return
            dialog = OvertimeDialog(employees)
            if dialog.exec():
                data = dialog.get_data()
                self.overtime_service.add_overtime(employee_id=data["employee_id"], annee=data["annee"],
                                                   semaine=data["semaine"], heures_contractuelles=data["heures_contractuelles"],
                                                   heures_realisees=data["heures_realisees"])
                self.load_data()
            if self.dashboard_page:
                self.window().data_changed.emit()
                self.dashboard_page.refresh()
        except Exception as e:

            QMessageBox.critical(self, "Erreur", str(e))

    def refresh(self):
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
            header = self.table.horizontalHeader()
            header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

        except Exception as e:
            QMessageBox.critical(self, "Erreur", str(e))

    def create_centered_item(self, value):
        item = QTableWidgetItem(str(value))
        item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
        return item



    def export_excel(self):

        filename, _ = QFileDialog.getSaveFileName(self, "Exporter les heures supplémentaires", "extract_rh_semaine.xlsx", "Excel (*.xlsx)")
        if not filename: return
        wb = Workbook()
        ws = wb.active
        week = datetime.now().isocalendar().week
        ws.title = f"extract_rh_semaine_{week}"
        # Suppression du quadrillage
        ws.sheet_view.showGridLines = False
        headers = ["Employé", "Année", "Semaine", "Heures contrat", "Heures réalisées", "Heures supplémentaires"]
        ws.append(headers)
        # Style entête
        for cell in ws[1]:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill(fill_type="solid", fgColor="0078D4")
            cell.alignment = Alignment(horizontal="center")
        overtimes = self.overtime_service.get_all()
        green_fill = PatternFill(fill_type="solid", fgColor="C6EFCE")

        red_fill = PatternFill(fill_type="solid", fgColor="FFC7CE")
        for overtime in overtimes:
            ws.append([
                f"{overtime.employee.prenom} {overtime.employee.nom}",
                overtime.annee,
                overtime.semaine,
                overtime.heures_contractuelles,
                overtime.heures_realisees,
                overtime.heures_supplementaires
            ])
            row = ws.max_row

            last_cell = ws.cell(row=row, column=6)

            if overtime.heures_supplementaires > 0:
                last_cell.fill = red_fill
            else:
                last_cell.fill = green_fill

        # Ajustement largeur colonnes
        for column in ws.columns:
            length = max(len(str(cell.value)) if cell.value is not None else 0 for cell in column)
            ws.column_dimensions[column[0].column_letter].width = length + 5

        for row in ws.iter_rows(min_row=1, max_row=ws.max_row, min_col=1, max_col=ws.max_column):
            for cell in row:
                cell.alignment = Alignment(horizontal="center", vertical="center")

        for row in range(1, ws.max_row + 1):
            ws.row_dimensions[row].height = 25

        # Création d'un vrai tableau Excel
        last_row = ws.max_row
        table = Table(displayName="HeuresSupplementaires", ref=f"A1:F{last_row}")
        style = TableStyleInfo(name="TableStyleMedium2", showFirstColumn=False, showLastColumn=False, showRowStripes=True, showColumnStripes=False)
        table.tableStyleInfo = style
        ws.add_table(table)
        wb.save(filename)
        QMessageBox.information(self, "Export", f"Export créé :\n{filename}")

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QTableWidget, QTableWidgetItem, QMessageBox, QHeaderView)

from services.timesheet_service import TimesheetService
from ui.dialogs.timesheet_dialog import TimesheetDialog
from services.overtime_service import OvertimeService
from PyQt6.QtWidgets import QMessageBox

class TimesheetsPage(QWidget):

    def __init__(self,dashboard_page):
        super().__init__()
        self.dashboard_page = dashboard_page
        self.service = TimesheetService()
        self.overtime_service = OvertimeService()
        self.setup_ui()
        self.refresh()

    def setup_ui(self):

        layout = QVBoxLayout()
        # Boutons
        button_layout = QHBoxLayout()
        self.btn_add = QPushButton("➕ Ajouter")
        self.btn_edit = QPushButton("✏️ Modifier")
        self.btn_delete = QPushButton("🗑 Supprimer")
        self.btn_refresh = QPushButton("🔄 Actualiser")

        self.btn_add.clicked.connect(self.add_timesheet)
        self.btn_edit.clicked.connect(self.edit_timesheet)
        self.btn_delete.clicked.connect(self.delete_timesheet)
        self.btn_refresh.clicked.connect(self.refresh)

        button_layout.addWidget(self.btn_add)
        button_layout.addWidget(self.btn_edit)
        button_layout.addWidget(self.btn_delete)
        button_layout.addStretch()
        button_layout.addWidget(self.btn_refresh)
        # Tableau
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels(["ID", "Employé", "Date", "Début", "Fin", "Pause", "Heures"])
        self.table.setColumnHidden(0, True)
        layout.addLayout(button_layout)
        layout.addWidget(self.table)
        self.setLayout(layout)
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

        self.btn_refresh.setStyleSheet(""" QPushButton { background-color: #0078D4; color: white; border: none;
                                                        border-radius: 8px; padding: 8px 15px; font-size: 12pt; 
                                                        font-weight: bold; min-height: 35px; }
                                            QPushButton:hover { background-color: #106EBE; }
                                            QPushButton:pressed { background-color: #005A9E; }
                                        """)
        self.btn_edit.setStyleSheet(""" QPushButton { background-color: #FFC107; color: white; border: none;
                                                        border-radius: 8px; padding: 8px 15px; font-size: 12pt; 
                                                        font-weight: bold; min-height: 35px; }
                                            QPushButton:hover { background-color: #E0A800; }
                                            QPushButton:pressed { background-color: #C69500; }
                                        """)
    def refresh(self):
        timesheets = self.service.get_all()
        self.table.setRowCount(len(timesheets))
        for row, ts in enumerate(timesheets):
            employee_name = ""
            if ts.employee:
                employee_name = f"{ts.employee.prenom} {ts.employee.nom}"
            heures = self.calculate_hours(ts)
            self.table.setItem(row, 0, self.create_centered_item(str(ts.id)))
            self.table.setItem(row, 1, self.create_centered_item(employee_name))
            self.table.setItem(row, 2, self.create_centered_item(str(ts.date_jour)))
            self.table.setItem(row, 3, self.create_centered_item(ts.heure_debut.strftime("%H:%M")))
            self.table.setItem(row, 4, self.create_centered_item(ts.heure_fin.strftime("%H:%M")))
            self.table.setItem(row, 5, self.create_centered_item(f"{ts.pause_minutes} min"))
            self.table.setItem(row, 6, self.create_centered_item(f"{heures:.2f} h"))
        self.table.resizeColumnsToContents()
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

    def create_centered_item(self, value):
        item = QTableWidgetItem(str(value))
        item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
        return item

    def calculate_hours(self, timesheet):

        from datetime import datetime
        start = datetime.combine(timesheet.date_jour, timesheet.heure_debut)
        end = datetime.combine(timesheet.date_jour, timesheet.heure_fin)
        hours = (end - start).total_seconds() / 3600
        hours -= timesheet.pause_minutes / 60
        return max(hours, 0)

    def add_timesheet(self):

        employees = self.service.get_employees()
        dialog = TimesheetDialog(employees, self)
        if dialog.exec():
            self.service.add(dialog.get_data())
            self.overtime_service.recalculate()
            self.window().data_changed.emit()
            self.refresh()

    def delete_timesheet(self):

        row = self.table.currentRow()
        if row < 0: return
        reply = QMessageBox.question(self, "Confirmation", "Supprimer ce pointage ?")
        if reply != QMessageBox.StandardButton.Yes: return
        timesheet_id = int(self.table.item(row, 0).text())
        self.service.delete(timesheet_id)
        self.overtime_service.recalculate()
        self.refresh()

    def edit_timesheet(self):
        row = self.table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Modification", "Veuillez sélectionner un pointage.")
            return
        timesheet_id = int(self.table.item(row, 0).text())
        timesheet = self.service.get_by_id(timesheet_id)
        if not timesheet: return
        employees = self.service.get_employees()
        dialog = TimesheetDialog(employees, self)
        dialog.load_data(timesheet)
        if dialog.exec():
            try:
                self.service.update(timesheet_id, dialog.get_data())
                # recalcul des heures supplémentaires
                self.overtime_service.recalculate()
                # rafraîchissement global
                self.window().data_changed.emit()

            except ValueError as e:
                QMessageBox.warning(self, "Erreur", str(e))
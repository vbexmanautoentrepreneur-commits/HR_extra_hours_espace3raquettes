from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QGridLayout, QLabel, QFrame, QPushButton, QMessageBox, QFileDialog,
                             QHBoxLayout)
from matplotlib.figure import Figure
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg

from services.backup_service import BackupService
from services.employee_service import EmployeeService
from services.overtime_service import OvertimeService
from ui.widgets.kpi_card import KpiCard

import shutil

class DashboardPage(QWidget):
    quit_requested = pyqtSignal()
    def __init__(self):
        super().__init__()
        self.employee_service = EmployeeService()
        self.overtime_service = OvertimeService()
        main_layout = QVBoxLayout()
        self.title = QLabel("<h1>Tableau de bord</h1>")
        self.title.setStyleSheet(""" font-size: 26px; font-weight: 700; color: #1F2937; margin-bottom: 30px; """)
        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)
        line.setStyleSheet(""" color: #D1D5DB; """)

        main_layout.addWidget(self.title)
        cards_layout = QGridLayout()
        self.card_employees = KpiCard("Employés", "0", "#0078D4")
        self.card_contracts = KpiCard("Contrats", "0", "#10B981")
        self.card_overtime = KpiCard("Heures supplémentaires", "0 h", "#EF4444")
        self.card_average = KpiCard("Moyenne / employé", "0 h", "#F59E0B")
        cards_layout.addWidget(self.card_employees, 0, 0)
        cards_layout.addWidget(self.card_contracts, 0, 1)
        cards_layout.addWidget(self.card_overtime, 0, 2)
        cards_layout.addWidget(self.card_average, 0, 3)
        main_layout.addWidget(line)
        main_layout.addLayout(cards_layout)
        main_layout.addWidget(line)
        # Graphique
        self.figure = Figure(figsize=(8, 4))
        self.canvas = FigureCanvasQTAgg(self.figure)
        main_layout.addWidget(self.canvas)
        button_layout= QHBoxLayout()
        self.btn_backup = QPushButton("💾 Sauvegarder la base")
        self.btn_restore = QPushButton("🔄 Restaurer une sauvegarde")
        self.btn_quit = QPushButton("❌ Quitter")
        button_layout.addWidget(self.btn_backup)
        button_layout.addWidget(self.btn_restore)
        button_layout.addWidget(self.btn_quit)
        main_layout.addLayout(button_layout)
        self.btn_backup.clicked.connect(self.backup_database)
        self.btn_restore.clicked.connect(self.restore_database)
        self.btn_quit.clicked.connect( self.quit_requested.emit)
        self.setLayout(main_layout)
        self.refresh()
        self.mystyle()

    def mystyle(self):
        self.btn_quit.setStyleSheet("""
                                    QPushButton { background-color: #dc3545; color: white; border: none; border-radius: 8px; 
                                                  padding: 8px 15px; font-size: 12pt; font-weight: bold; min-height: 35px; }
                                    QPushButton:hover { background-color: #c82333; }
                                    """)
        self.btn_backup.setStyleSheet("""
        QPushButton {
            background-color: #28a745;
            color: white;
            border: none;
            border-radius: 8px;
            padding: 8px 15px;
            font-size: 12pt;
            font-weight: bold;
            min-height: 35px;
        }
        QPushButton:hover {
            background-color: #218838;
        }
        QPushButton:pressed {
            background-color: #1e7e34;
        }
        """)
        self.btn_restore.setStyleSheet("""
        QPushButton {
            background-color: #fd7e14;
            color: white;
            border: none;
            border-radius: 8px;
            padding: 8px 15px;
            font-size: 12pt;
            font-weight: bold;
            min-height: 35px;
        }
        QPushButton:hover {
            background-color: #e66a00;
        }
        QPushButton:pressed {
            background-color: #cc5c00;
        }
        """)


    def refresh(self):

        employees = (self.employee_service.get_all())
        overtimes = (self.overtime_service.get_all())
        nb_employees = len(employees)
        total_overtime = sum(overtime.heures_supplementaires for overtime in overtimes)
        average = 0
        if nb_employees > 0:
            average = (total_overtime / nb_employees)
        self.card_employees.set_value(nb_employees)
        self.card_contracts.set_value(nb_employees)
        self.card_overtime.set_value(f"{total_overtime:.1f} h")
        self.card_average.set_value(f"{average:.1f} h")
        self.refresh_chart(employees)


    def refresh_stats(self):
        employees = self.employee_service.get_all()
        overtimes = self.overtime_service.get_all()
        total_heures_supp = sum(overtime.heures_supplementaires for overtime in overtimes)

        self.card_employees.set_value(len(employees))
        self.card_overtime.set_value(f"{total_heures_supp:.1f} h")
        self.card_contracts.set_value(len(employees))

    def refresh_chart(self, employees):

        self.figure.clear()
        ax = self.figure.add_subplot(111)
        labels = []
        values = []
        for employee in employees:
            total = sum(overtime.heures_supplementaires for overtime in employee.overtimes)
            labels.append(f"{employee.prenom}")
            values.append(total)

        if labels:
            ax.bar(labels, values, color="#0078D4")
            ax.set_title("Heures supplémentaires par employé")
            ax.set_ylabel("Heures")
            ax.grid(axis="y", linestyle="--", alpha=0.3)

        self.canvas.draw()

    def restore_database(self):
        BackupService.create_backup()  # sécurité
        filename, _ = QFileDialog.getOpenFileName(self, "Choisir une sauvegarde", "backups", "Base SQLite (*.db)")
        if not filename:
            return
        reply = QMessageBox.question(self, "Confirmation", "La base actuelle va être remplacée. Continuer ?",
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if reply == QMessageBox.StandardButton.Yes:
            shutil.copy2(filename, "database.db")
            QMessageBox.information(self, "Restauration", "Sauvegarde restaurée.\nRedémarrez l'application.")

    def backup_database(self):
        BackupService.create_backup()

        QMessageBox.information(self, "Sauvegarde", "Sauvegarde créée avec succès.")
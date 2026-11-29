from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QGridLayout,QLabel,QFrame)
from matplotlib.figure import Figure
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from services.employee_service import EmployeeService
from services.overtime_service import OvertimeService
from ui.widgets.kpi_card import KpiCard

class DashboardPage(QWidget):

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
        #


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
        self.setLayout(main_layout)
        self.refresh()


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
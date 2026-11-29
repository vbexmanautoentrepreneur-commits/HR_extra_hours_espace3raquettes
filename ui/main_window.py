from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QListWidget,
    QStackedWidget
)

from ui.pages.dashboard_page import DashboardPage
from ui.pages.employees_page import EmployeesPage
from ui.pages.timesheets_page import TimesheetsPage
from ui.pages.overtime_page import OvertimePage


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle(
            "Gestion des heures supplémentaires"
        )

        self.resize(1400, 800)

        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Layout principal
        main_layout = QHBoxLayout(central_widget)

        # Menu de gauche
        self.menu = QListWidget()

        self.menu.addItems([
            "Tableau de bord",
            "Employés",
            "Pointages",
            "Heures supplémentaires"
        ])

        # Zone centrale
        self.pages = QStackedWidget()

        # Création des pages
        self.dashboard_page = DashboardPage()
        self.timesheets_page = TimesheetsPage(dashboard_page=self.dashboard_page)
        self.overtime_page = OvertimePage(dashboard_page=self.dashboard_page)
        self.employees_page = EmployeesPage(dashboard_page=self.dashboard_page)

        self.timesheets_page = TimesheetsPage()

        self.overtime_page = OvertimePage()

        # Ajout des pages
        self.pages.addWidget(
            self.dashboard_page
        )

        self.pages.addWidget(
            self.employees_page
        )

        self.pages.addWidget(
            self.timesheets_page
        )

        self.pages.addWidget(
            self.overtime_page
        )

        # Changement de page
        self.menu.currentRowChanged.connect(
            self.pages.setCurrentIndex
        )

        # Assemblage
        main_layout.addWidget(
            self.menu,
            1
        )

        main_layout.addWidget(
            self.pages,
            4
        )

        # Page par défaut
        self.menu.setCurrentRow(0)
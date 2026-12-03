from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import QMainWindow, QWidget, QHBoxLayout, QListWidget, QStackedWidget, QStatusBar, QMessageBox
from ui.pages.dashboard_page import DashboardPage
from ui.pages.employees_page import EmployeesPage
from ui.pages.timesheets_page import TimesheetsPage
from ui.pages.overtime_page import OvertimePage
from PyQt6.QtCore import pyqtSignal

APP_VERSION = "1.0.0"
APP_AUTHOR = "Espace 3 Raquettes"
APP_YEAR = "2026"

class MainWindow(QMainWindow):
    data_changed = pyqtSignal()
    def __init__(self):
        super().__init__()
        self.dashboard_page = DashboardPage()
        self.employees_page = EmployeesPage()
        # self.contracts_page = ContractsPage()
        self.timesheets_page = TimesheetsPage( self.dashboard_page)
        self.overtime_page = OvertimePage()
        self.statusbar = QStatusBar()
        self.setStatusBar(self.statusbar)
        self.statusbar.showMessage(f"Version {APP_VERSION} | © {APP_YEAR} {APP_AUTHOR} | Tous droits réservés")
        self.statusBar().setStyleSheet(""" QStatusBar { background-color: #f8f9fa; border-top: 1px solid #ced4da; font-size: 14pt;
        font-weight: bold;} """)
        # Connexion du signal aux méthodes refresh
        self.data_changed.connect(self.dashboard_page.refresh)
        if hasattr(self.employees_page, "refresh"):
            self.data_changed.connect(self.employees_page.refresh)
        # if hasattr(self.contracts_page, "refresh"):
        #     self.data_changed.connect(self.contracts_page.refresh)
        if hasattr(self.timesheets_page, "refresh"):
            self.data_changed.connect(self.timesheets_page.refresh)
        if hasattr(self.overtime_page, "refresh"):
            self.data_changed.connect(self.overtime_page.refresh)
        # if hasattr(self.leaves_page, "refresh"):
        #     self.data_changed.connect(self.leaves_page.refresh)

        self.setWindowTitle("Gestion des heures supplémentaires")
        self.resize(1400, 800)
        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        # Layout principal
        main_layout = QHBoxLayout(central_widget)
        # Menu de gauche
        self.menu = QListWidget()
        self.menu.addItems(["Tableau de bord", "Employés", "Pointages", "Heures supplémentaires"])
        # Zone centrale
        self.pages = QStackedWidget()
        # Création des pages
        self.dashboard_page = DashboardPage()
        self.timesheets_page = TimesheetsPage(dashboard_page=self.dashboard_page)
        self.overtime_page = OvertimePage(dashboard_page=self.dashboard_page)
        self.employees_page = EmployeesPage(dashboard_page=self.dashboard_page)
        self.timesheets_page = TimesheetsPage(dashboard_page=self.dashboard_page)
        self.overtime_page = OvertimePage()
        # Ajout des pages
        self.pages.addWidget(self.dashboard_page)
        self.pages.addWidget(self.employees_page)
        self.pages.addWidget(self.timesheets_page)
        self.pages.addWidget(self.overtime_page)
        # Changement de page
        self.menu.currentRowChanged.connect(self.pages.setCurrentIndex)
        self.menu.currentRowChanged.connect(self.change_page)
        self.dashboard_page.quit_requested.connect(
            self.close_application
        )
        # Assemblage
        main_layout.addWidget(self.menu, 1)
        main_layout.addWidget(self.pages, 4)
        # Page par défaut
        self.menu.setCurrentRow(0)

    def closeEvent(self, event):
        self.close_application()

    def close_application(self):
        reply = QMessageBox.question(
            self,
            "Quitter",
            "Voulez-vous vraiment quitter l'application ?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No
        )

        if reply == QMessageBox.StandardButton.Yes:
            self.close()

    def change_page(self, index):
        self.pages.setCurrentIndex(index)
        # if index == 0:  # Tableau de bord
        self.refresh_all_pages()

    def refresh_all_pages(self):
        if hasattr(self, "dashboard_page"):
            self.dashboard_page.refresh()

        if hasattr(self, "employees_page"):
            self.employees_page.refresh()

        # if hasattr(self, "contracts_page"):
        #     self.contracts_page.refresh()

        if hasattr(self, "timesheets_page"):
            self.timesheets_page.refresh()

        if hasattr(self, "overtime_page"):
            self.overtime_page.refresh()

        # if hasattr(self, "leaves_page"):
        #     self.leaves_page.refresh()
from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QPushButton,
    QTableWidget
)


class TimesheetsPage(QWidget):

    def __init__(self, dashboard_page=None):

        super().__init__()

        self.dashboard_page = dashboard_page

        layout = QVBoxLayout(self)

        self.btn_add = QPushButton(
            "Ajouter un pointage"
        )

        self.table = QTableWidget()

        layout.addWidget(
            self.btn_add
        )

        layout.addWidget(
            self.table
        )
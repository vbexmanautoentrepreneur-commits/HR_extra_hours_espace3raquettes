from PyQt6.QtWidgets import (
    QFrame,
    QLabel,
    QVBoxLayout
)
from PyQt6.QtCore import Qt


class KpiCard(QFrame):

    def __init__(
        self,
        title: str,
        value: str = "0",
        color: str = "#0078D4"
    ):
        super().__init__()

        self.setObjectName("kpiCard")

        layout = QVBoxLayout()

        self.title_label = QLabel(title)
        self.title_label.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        self.title_label.setStyleSheet("""
            font-size: 12px;
            color: #666666;
            border: none;
        """)

        self.value_label = QLabel(str(value))
        self.value_label.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        self.value_label.setStyleSheet(f"""
            font-size: 28px;
            font-weight: bold;
            color: {color};
            border: none;
        """)

        layout.addWidget(self.title_label)
        layout.addWidget(self.value_label)

        self.setLayout(layout)

        self.setMinimumHeight(120)

    def set_value(self, value):

        self.value_label.setText(
            str(value)
        )

    def set_color(self, color):

        self.value_label.setStyleSheet(f"""
            font-size: 28px;
            font-weight: bold;
            color: {color};
            border: none;
        """)
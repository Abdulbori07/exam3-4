import sys
from PyQt6.QtWidgets import (
QApplication, QWidget, QVBoxLayout,
QLineEdit, QPushButton, QTableWidget, QTableWidgetItem ,QLabel 
)

class StudentApp(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Список студентов")
        self.resize(400, 300)

        layout = QVBoxLayout()

        self.label = QLabel("Имя студента:")
        self.name_input = QLineEdit()

        self.add_button = QPushButton("Добавить")
        self.add_button.clicked.connect(self.add_student)
        self.table = QTableWidget()
        self.table.setColumnCount(1)
        self.table.setHorizontalHeaderLabels(["Имя студента"])

        layout.addWidget(self.label)
        layout.addWidget(self.name_input)
        layout.addWidget(self.add_button)
        layout.addWidget(self.table)

        self.setLayout(layout)

    def add_student(self):
        name = self.name_input.text().strip()

        if name:
            row = self.table.rowCount()
            self.table.insertRow(row)
            self.table.setItem(row, 0, QTableWidgetItem(name))

            self.name_input.clear()


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = StudentApp()
    window.show()

    sys.exit(app.exec())
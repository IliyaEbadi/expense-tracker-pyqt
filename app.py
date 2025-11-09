from PyQt6.QtWidgets import QWidget, QLabel, QPushButton, QLineEdit, QComboBox,QDateEdit, QTableWidget, QHBoxLayout, QVBoxLayout, QMessageBox, QTableWidgetItem, QHeaderView

from PyQt6.QtCore import QDate, Qt
from database import fetch_expenses, add_expenses, delete_expenses

class ExpenseApp(QWidget):
    def __init__(self):
        super().__init__()
        self.settings()
        self.initUI()
        self.load_table_data() 

    
    def settings(self):
        self.setGeometry(750, 300, 500, 500)
        self.setWindowTitle("Expense Tracker APP")

    def initUI(self):
        self.date_box = QDateEdit()
        self.date_box.setDate(QDate.currentDate())
        self.dropdown = QComboBox()
        self.amount = QLineEdit()
        self.description = QLineEdit()

        self.btn_add = QPushButton("Add Expense")
        self.btn_delete = QPushButton("Delete Expense")

        self.table = QTableWidget(0,5)
        self.table.setHorizontalHeaderLabels(["ID","Date", "Category", "Amount", "Description"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

        self.setup_layout()
        self.populate_dropdown()

        self.btn_add.clicked.connect(self.add_expenses)
        self.btn_delete.clicked.connect(self.delete_expenses)
        self.apply_styles()
        self.btn_add.setObjectName("btn_add")
        self.btn_delete.setObjectName("btn_delete")

    def setup_layout(self):
            master = QVBoxLayout()
            row1 = QHBoxLayout()
            row2 = QHBoxLayout()
            row3 = QHBoxLayout()

            row1.addWidget(QLabel("Date"))
            row1.addWidget(self.date_box)
            row1.addWidget(QLabel("Category"))
            row1.addWidget(self.dropdown)

            row2.addWidget(QLabel("Amount"))
            row2.addWidget(self.amount)
            row2.addWidget(QLabel("description"))
            row2.addWidget(self.description)

            row3.addWidget(self.btn_add)
            row3.addWidget(self.btn_delete)

            master.addLayout(row1)
            master.addLayout(row2)
            master.addLayout(row3)
            master.addWidget(self.table)

            self.setLayout(master)
    
    def apply_styles(self):
        self.setStyleSheet("""
        QWidget {
            background-color: #e6ecf3;
            font-family: Segoe UI, Arial, sans-serif;
            font-size: 14px;
            color: #2c3e50;
        }

        QLabel {
            font-size: 15px;
            font-weight: bold;
            color: #2c3e50;
            padding: 4px;
        }

        QLineEdit, QComboBox, QDateEdit {
            background-color: #ffffff;
            border: 1px solid #b0bfc6;
            border-radius: 8px;
            padding: 5px 8px;
            font-size: 14px;
        }

        QLineEdit:hover, QComboBox:hover, QDateEdit:hover {
            border: 1px solid #3498db;
        }

        QLineEdit:focus, QComboBox:focus, QDateEdit:focus {
            border: 1px solid #2980b9;
            background-color: #f9fcff;
        }

        QPushButton {
            font-size: 14px;
            font-weight: bold;
            border-radius: 8px;
            padding: 6px 12px;
            color: white;
        }

        QPushButton#btn_add {
            background-color: #27ae60;       
        }
        QPushButton#btn_add:hover {
            background-color: #2ecc71;
        }

        QPushButton#btn_delete {
            background-color: #c0392b;       
        }
        QPushButton#btn_delete:hover {
            background-color: #e74c3c;
        }

        QTableWidget {
            background-color: #ffffff;
            alternate-background-color: #f4f6f8;
            gridline-color: #d0d7de;
            selection-background-color: #3498db;
            selection-color: white;
            border: 1px solid #cfd9e1;
            font-size: 13px;
        }

        QHeaderView::section {
            background-color: #dce3eb;
            font-weight: bold;
            border: none;
            padding: 5px;
        }
    """)

    def populate_dropdown(self):
         categories = ["Food", "Rent", "Bills", "Shopping", "Other"]
         self.dropdown.addItems(categories)

    def load_table_data(self):
         expenses = fetch_expenses()
         self.table.setRowCount(0)
         for row_idx, expense in enumerate(expenses):
              self.table.insertRow(row_idx)
              for col_idx, data in enumerate(expense):
                   self.table.setItem(row_idx, col_idx, QTableWidgetItem(str(data)))    
    def clear_inputs(self):
         self.date_box.setDate(QDate.currentDate())
         self.dropdown.setCurrentIndex(0)
         self.amount.clear()
         self.description.clear()
    def add_expenses(self):
         date = self.date_box.date().toString("yyyy-MM-dd")
         category = self.dropdown.currentText()
         amount = self.amount.text()
         description = self.description.text()

         if not amount or not description:
              QMessageBox.warning(self, "Input Error", "Amount and description can not be empty")
              return   
         
         if add_expenses(date, category, amount, description):
              self.load_table_data()
              self.clear_inputs()
         else:
              QMessageBox.critical(self, "Error", "Failed to add expense")
    def delete_expenses(self):
         selected_row = self.table.currentRow()
         if selected_row == -1:
            QMessageBox.warning(self, "uh oh", "you need to choose a row to delete.")
            return
    
         expense_id = int(self.table.item(selected_row, 0).text())
         confirm = QMessageBox.question(self,"Confirm", "Are you sure you want to delete?", QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)

         if confirm == QMessageBox.StandardButton.Yes and delete_expenses(expense_id):
              self.load_table_data()
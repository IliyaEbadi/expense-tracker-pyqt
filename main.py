import sys
from PyQt6.QtWidgets import QApplication, QMessageBox
from app import ExpenseApp
from database import init_db

def main():
    app = QApplication(sys.argv)
    if not init_db("expense.db"):
        QMessageBox.critical(None, "Error", "Could not load your database...")
        sys.exit(1)


    window = ExpenseApp()
    window.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()
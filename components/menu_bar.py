from PyQt6.QtWidgets import QMainWindow, QMenuBar
from PyQt6.QtGui import QAction
from utils.calculator import Calculator

class MenuBar(QMainWindow):
    def __init__(self, calculator: Calculator):
        super().__init__()
        self.__calculator = calculator
        self.__menu_bar = QMenuBar(self)
        self.__setup_menu()

    @property
    def menu_bar(self) -> QMenuBar:
        return self.__menu_bar

    def __setup_menu(self) -> None:
        operations_menu = self.__menu_bar.addMenu("Operations")

        operations = [
            ("Add (+)", "+"),
            ("Subtract (-)", "-"),
            ("Multiply (*)", "*"),
            ("Divide (/)", "/")
        ]

        for name, operator in operations:
            action = QAction(name, self)
            action.triggered.connect(lambda _, op=operator: self.__calculator.append_operator(op))

            operations_menu.addAction(action)
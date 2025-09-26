from typing import Callable
from PyQt6.QtWidgets import QMainWindow, QMenuBar
from PyQt6.QtGui import QAction
from utils.calculator import Calculator

class MenuBar(QMainWindow):
    def __init__(self, calculator: Calculator):
        super().__init__()
        self._calculator = calculator
        self._menu_bar = QMenuBar(self)
        self._setup_menu()

    @property
    def menu_bar(self) -> QMenuBar:
        return self._menu_bar

    def _setup_menu(self) -> None:
        operations_menu = self._menu_bar.addMenu("Operations")

        operations = [
            ("Add (+)", "+"),
            ("Subtract (-)", "-"),
            ("Multiply (*)", "*"),
            ("Divide (/)", "/")
        ]

        for name, operator in operations:
            action = QAction(name, self)
            action.triggered.connect(lambda: self._calculator.append_operator(operator))
            operations_menu.addAction(action)
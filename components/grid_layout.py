from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import QWidget, QTextEdit, QGridLayout
from components.button import OperationButton
from utils.calculator import Calculator

class GridLayout(QWidget):
    # Private  Variables
    
    _FONT_SIZE = 16
    _BUTTON_SIZE = 60

    def __init__(self, calculator: Calculator):
        super().__init__()
        self._calculator = calculator
        self._setup_layout()

    def _setup_layout(self) -> None:
        input_text = QTextEdit()
        input_text.setFontPointSize(self._FONT_SIZE)
        self._calculator.add_text_edit(input_text)

        grid = QGridLayout()
        grid.addWidget(input_text, 0, 0, 1, 3)

        # Button configurations
        buttons = [
            (9, self._calculator.append_number, 1, 0),
            ("AC", self._calculator.clear, 1, 1),
            ("*", self._calculator.append_operator, 1, 2),
            (5, self._calculator.append_number, 2, 0),
            (6, self._calculator.append_number, 2, 1),
            ("/", self._calculator.append_operator, 2, 2),
            (1, self._calculator.append_number, 3, 0),
            (3, self._calculator.append_number, 3, 1),
            ("-", self._calculator.append_operator, 3, 2),
            (0, self._calculator.append_number, 4, 0),
            ("=", self._calculator.append_operator, 4, 1),
            ("+", self._calculator.append_operator, 4, 2)
        ]

        for value, callback, row, col in buttons:
            button = OperationButton(str(value), callback, self._BUTTON_SIZE, self._FONT_SIZE)
            grid.addWidget(button, row, col)

        grid.setVerticalSpacing(5)
        grid.setHorizontalSpacing(5)
        self.setLayout(grid)
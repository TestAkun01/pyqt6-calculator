from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import QWidget, QTextEdit, QVBoxLayout, QHBoxLayout
from components.button import OperationButton
from utils.calculator import Calculator

class CombinationLayout(QWidget):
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

        main_layout = QVBoxLayout()
        main_layout.addWidget(input_text)

        # Button configurations
        button_rows = [
            [(9, self._calculator.append_number), ("AC", self._calculator.clear), ("*", self._calculator.append_operator)],
            [(5, self._calculator.append_number), (6, self._calculator.append_number), ("/", self._calculator.append_operator)],
            [(1, self._calculator.append_number), (3, self._calculator.append_number), ("-", self._calculator.append_operator)],
            [(0, self._calculator.append_number), ("=", self._calculator.append_operator), ("+", self._calculator.append_operator)]
        ]

        for row in button_rows:
            row_layout = QHBoxLayout()
            for value, callback in row:
                button = OperationButton(str(value), callback, self._BUTTON_SIZE, self._FONT_SIZE)
                row_layout.addWidget(button)
            main_layout.addLayout(row_layout)

        main_layout.setSpacing(5)
        self.setLayout(main_layout)
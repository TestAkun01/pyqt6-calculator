from PyQt6.QtWidgets import QWidget, QLineEdit, QGridLayout
from PyQt6.QtCore import Qt
from components.button import OperationButton
from utils.calculator import Calculator

class GridLayout(QWidget):
    # Private  Variables
    
    __FONT_SIZE = 16
    __TEXT_EDIT_HEIGHT = 80
    def __init__(self, calculator: Calculator):
        super().__init__()
        self.__calculator = calculator
        self.__setup_layout()

    def __setup_layout(self) -> None:
        input_text = QLineEdit()
        font = input_text.font()
        font.setPointSize(self.__FONT_SIZE)
        input_text.setFont(font)
        input_text.setFixedHeight(self.__TEXT_EDIT_HEIGHT)
        input_text.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)

        self.__calculator.add_text_edit(input_text)

        grid = QGridLayout()
        grid.addWidget(input_text, 0, 0, 1, 3)

        buttons = [
            (9, self.__calculator.append_number, 1, 0),
            ("AC", self.__calculator.clear, 1, 1),
            ("*", self.__calculator.append_operator, 1, 2),
            (5, self.__calculator.append_number, 2, 0),
            (6, self.__calculator.append_number, 2, 1),
            ("/", self.__calculator.append_operator, 2, 2),
            (1, self.__calculator.append_number, 3, 0),
            (3, self.__calculator.append_number, 3, 1),
            ("-", self.__calculator.append_operator, 3, 2),
            (0, self.__calculator.append_number, 4, 0),
            ("=", self.__calculator.append_operator, 4, 1),
            ("+", self.__calculator.append_operator, 4, 2)
        ]

        for value, callback, row, col in buttons:
            button = OperationButton(str(value), callback, self.__FONT_SIZE)
            grid.addWidget(button, row, col)

        grid.setVerticalSpacing(2)
        grid.setHorizontalSpacing(2)
        self.setLayout(grid)
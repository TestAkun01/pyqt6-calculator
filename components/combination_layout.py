from PyQt6.QtWidgets import QWidget, QLineEdit, QVBoxLayout, QHBoxLayout
from PyQt6.QtCore import Qt
from components.button import OperationButton
from utils.calculator import Calculator

class CombinationLayout(QWidget):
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
        input_text.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignVCenter)

        self.__calculator.add_text_edit(input_text)

        main_layout = QVBoxLayout()
        main_layout.addWidget(input_text)

        button_rows = [
            [(9, self.__calculator.append_number), ("AC", self.__calculator.clear), ("*", self.__calculator.append_operator)],
            [(5, self.__calculator.append_number), (6, self.__calculator.append_number), ("/", self.__calculator.append_operator)],
            [(1, self.__calculator.append_number), (3, self.__calculator.append_number), ("-", self.__calculator.append_operator)],
            [(0, self.__calculator.append_number), ("=", self.__calculator.append_operator), ("+", self.__calculator.append_operator)]
        ]

        for row in button_rows:
            row_layout = QHBoxLayout()
            for value, callback in row:
                button = OperationButton(str(value), callback, self.__FONT_SIZE)
                row_layout.addWidget(button)
            main_layout.addLayout(row_layout)

        main_layout.setSpacing(2)
        self.setLayout(main_layout)
from typing import Callable
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import QPushButton

class OperationButton(QPushButton):
    def __init__(self, text: str, callback: Callable[[str], None], fixed_size: int = 0, font_size: int = 0):
        super().__init__()
        self.setText(text)
        
        if fixed_size > 0:
            self.setFixedSize(fixed_size, fixed_size)
        
        if font_size > 0:
            font = QFont()
            font.setPointSize(font_size)
            self.setFont(font)
        
        self.clicked.connect(lambda: callback(text))
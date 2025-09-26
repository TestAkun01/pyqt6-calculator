from typing import Callable
from PyQt6.QtWidgets import QPushButton, QSizePolicy

class OperationButton(QPushButton):
    def __init__(self, text: str, callback: Callable[[str], None], font_size: int = 0):
        super().__init__()
        self.setText(text)
        
        if font_size > 0:
            font = self.font()
            font.setPointSize(font_size)
            self.setFont(font)

        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        if text == "AC":
            self.clicked.connect(lambda: callback())
        else:
            self.clicked.connect(lambda: callback(text))
from typing import List
from PyQt6.QtWidgets import QTextEdit
import re

class Calculator:
    def __init__(self):
        self._expression: str = ""
        self._operator: str | None = None
        self._text_edits: List[QTextEdit] = []

    def add_text_edit(self, text_edit: QTextEdit) -> None:
        self._text_edits.append(text_edit)

    def _update_text_edits(self) -> None:
        for text_edit in self._text_edits:
            text_edit.setText(self._expression)

    def append_number(self, number: str) -> None:
        self._expression += number
        self._update_text_edits()

    def append_operator(self, operator: str) -> None:
        last_char = self._expression[-1] if self._expression else ""
        self._calculate(last_char)
        if operator == "=":
            self._calculate(last_char)
            self._update_text_edits()
            return

        if last_char in "+/*" and operator == "-":
            self._expression += operator
        elif last_char not in "-+/*":
            self._expression += operator
            self._operator = operator
        self._update_text_edits()

    def _calculate(self, last_char: str) -> None:
        if self._operator and last_char not in "-+/*":
            try:
                cleaned_expression = re.sub(r'\b0+(\d+)', r'\1', self._expression)
                self._expression = str(eval(cleaned_expression))
                self._operator = None
            except ZeroDivisionError:
                self._expression = "Cannot divide by zero"
                self._operator = None
            except Exception:
                self._expression = "Error"
                self._operator = None

    def clear(self) -> None:
        self._expression = ""
        self._operator = None
        self._update_text_edits()

    def __str__(self) -> str:
        return self._expression
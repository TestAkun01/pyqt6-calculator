import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QTabWidget
from components.grid_layout import GridLayout
from components.combination_layout import CombinationLayout
from components.menu_bar import MenuBar
from utils.calculator import Calculator

class CalculatorApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self._calculator = Calculator()
        self._setup_ui()

    def _setup_ui(self) -> None:
        self.setWindowTitle("Calculator Application")
        
        # Setup tabs
        tabs = QTabWidget()
        tabs.setTabPosition(QTabWidget.TabPosition.North)
        tabs.setMovable(True)
        
        # Add layouts to tabs
        tabs.addTab(GridLayout(self._calculator), "Grid Layout")
        tabs.addTab(CombinationLayout(self._calculator), "Combination Layout")
        
        # Setup menu
        menu = MenuBar(self._calculator)
        self.setMenuBar(menu.menu_bar)
        self.setCentralWidget(tabs)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CalculatorApp()
    window.show()
    sys.exit(app.exec())
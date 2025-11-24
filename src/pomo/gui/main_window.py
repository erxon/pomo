from PyQt6.QtWidgets import QMainWindow, QHBoxLayout, QWidget, QStackedWidget
from PyQt6.QtCore import QSettings
from .components.sidebar import Sidebar
from .components.content_area import ContentArea

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.settings = QSettings("Eton", "Pomo")
        self.init_ui()
        self.load_settings()
    
    def init_ui(self):
        self.setWindowTitle("Pomo")
        self.setGeometry(100, 100, 1200, 800)

        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Layout
        layout = QHBoxLayout(central_widget)

        # Create components
        self.sidebar = Sidebar()
        self.content_area = ContentArea()
        self.content_stack = QStackedWidget()

        self.content_stack.addWidget(self.content_area.home())
        self.content_stack.addWidget(self.content_area.journal())
        self.content_stack.addWidget(self.content_area.profile())

        self.sidebar.itemClicked.connect(self.change_page)


        # Add components to layout
        layout.addWidget(self.sidebar)
        layout.addWidget(self.content_stack, 1)

        self.setLayout(layout)
    
    def load_settings(self):
        geometry = self.settings.value("geometry")
        if geometry:
            self.restoreGeometry(geometry)

    def change_page(self, item):
        print(item.text())
        pages_titles = ["Home", "Journal", "Profile"]
        index = pages_titles.index(item.text())
        self.content_stack.setCurrentIndex(index)
    
    def closeEvent(self, a0):
        # Save settings on close
        self.settings.setValue("geometry", self.saveGeometry())
        super().closeEvent(a0)
    
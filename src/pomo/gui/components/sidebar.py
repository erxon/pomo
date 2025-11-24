import PyQt6.QtWidgets as QtWidgets

class Sidebar(QtWidgets.QListWidget):
    def __init__(self):
        super().__init__()
        self.addItems(["Home", "Journal", "Profile", "Settings", "Logout"])
        self.setFixedWidth(150)


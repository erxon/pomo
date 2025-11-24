"""
Pages
"""

from PyQt6.QtWidgets import QWidget, QLabel, QVBoxLayout, QPushButton, QFrame

class ContentArea(QFrame):
    def __init__(self):
        super().__init__()
    def home(self) -> QFrame:
        self.label = QLabel("Content")
        
        layout = QVBoxLayout()
        play_button = QPushButton("Play")
        pause_button = QPushButton("Pause")
        timer = QLabel("25:00")

        layout.addWidget(self.label)

        layout.addWidget(timer)
        layout.addWidget(play_button)
        layout.addWidget(pause_button)

        self.setLayout(layout)

        return self
    
    def journal(self) -> QFrame:
        label = QLabel("Journal")

        layout = QVBoxLayout()

        layout.addWidget(label)
        return self

    def profile(self) -> QFrame:
        label = QLabel("Profile")

        layout = QVBoxLayout()

        layout.addWidget(label)
        return self
    
    def settings(self) -> QFrame:
        label = QLabel("Settings")
        
        layout = QVBoxLayout()

        layout.addWidget(label)
        return self

    def logout(self) -> QFrame:
        label = QLabel("Logout")
        
        layout = QVBoxLayout()

        layout.addWidget(label)
        return self

        
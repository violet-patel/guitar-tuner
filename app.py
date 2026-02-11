from PyQt6.QtCore import QSize, Qt
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Guitar Tuner")

        self.button_start = QPushButton("Start")
        self.button_start.clicked.connect(self.clicked)

        self.button_stop = QPushButton("Stop")
        self.button_stop.setDisabled(True)

        self.setFixedSize(QSize(900, 700))

        self.setCentralWidget(self.button_start)

    def clicked(self):
        self.button_start.setEnabled(False)
        self.button_stop.setEnabled(True)
        self.setWindowTitle("Running - Guitar Tuner")


app = QApplication([])

window = MainWindow()
window.show()

app.exec()

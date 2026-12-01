import sys
from PySide6.QtWidgets import QApplication, QMainWindow

app = QApplication(sys.argv)
window = QMainWindow()
window.resize(800, 600)

window.setStyleSheet("""
QMainWindow{
border-image: url(images/logo.jpg) 0 0 0 0 stretch stretch; }
""")

window.show()
sys.exit(app.exec())
import random
import sys
from datetime import datetime

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication, QMainWindow

import db
import seed
from design import Ui_MainWindow

free_style = "background: rgba(70, 200, 120, 70); border: 1px solid rgba(140, 240, 170, 150); border-radius: 8px;"
busy_style = "background: rgba(230, 80, 80, 90); border: 1px solid rgba(255, 150, 150, 160); border-radius: 8px;"


def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        db.create_tables()
        if db.count_spots() == 0:
            seed.fill()

        self.spots = [self.ui.lblSpot1, self.ui.lblSpot2, self.ui.lblSpot3]
        self.is_open = False

        self.ui.radioAuto.toggled.connect(self.change_mode)
        self.ui.btnOpen.clicked.connect(self.open_barrier)
        self.ui.btnClose.clicked.connect(self.close_barrier)

        self.timer = QTimer()
        self.timer.timeout.connect(self.random_car)

        self.change_mode()
        self.update_info()

    def change_mode(self):
        auto = self.ui.radioAuto.isChecked()
        self.ui.btnOpen.setEnabled(not auto)
        self.ui.btnClose.setEnabled(not auto)
        if auto:
            self.timer.start(3000)
            self.ui.statusbar.showMessage("Автоматический режим")
        else:
            self.timer.stop()
            self.ui.statusbar.showMessage("Ручной режим")

    def open_barrier(self):
        if not self.is_open:
            self.is_open = True
            db.barrier("открыт", now())
            self.update_info()

    def close_barrier(self):
        if self.is_open:
            self.is_open = False
            db.barrier("закрыт", now())
            self.update_info()

    def random_car(self):
        free = db.free_spots()
        busy = db.busy_spots()

        if random.randint(0, 1) == 0:
            if not free:
                self.ui.statusbar.showMessage("Мест нет, въезд запрещён")
                return
            self.open_barrier()
            db.car_in(random.choice(db.free_cars()), random.choice(free), now())
            self.ui.statusbar.showMessage("Машина заехала")
        else:
            if not busy:
                return
            self.open_barrier()
            db.car_out(random.choice(busy), now())
            self.ui.statusbar.showMessage("Машина выехала")

        self.update_info()
        QTimer.singleShot(1500, self.close_barrier)

    def update_info(self):
        self.ui.lblTotal.setText(str(db.count_spots()))
        self.ui.lblFree.setText(str(db.count_free()))
        self.ui.lblBusy.setText(str(db.count_busy()))
        self.ui.lblOpens.setText(str(db.count_opens()))

        for label, spot in zip(self.spots, db.get_spots()):
            spot_id, busy, plate = spot
            if busy:
                label.setText(f"Место {spot_id}\n{plate}")
                label.setStyleSheet(busy_style)
            else:
                label.setText(f"Место {spot_id}\nсвободно")
                label.setStyleSheet(free_style)

        if self.is_open:
            self.ui.lblBarrier.setText("Состояние: открыт")
            self.ui.lblBarrier.setStyleSheet("color: #8fe3a2;")
        else:
            self.ui.lblBarrier.setText("Состояние: закрыт")
            self.ui.lblBarrier.setStyleSheet("color: #ff9e9e;")

app = QApplication(sys.argv)
window = MainWindow()
window.show()
app.exec()
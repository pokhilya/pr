import sys
from datetime import datetime
import serial
from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication, QMainWindow

import db
from design import Ui_MainWindow

PORT = "COM3"
CAR_DIST = 10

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
            for i in range(3):
                db.add_spot()

        db.cur.execute("UPDATE spots SET busy = 0, car_id = NULL")
        db.conn.commit()

        self.spots = [self.ui.lblSpot1, self.ui.lblSpot2, self.ui.lblSpot3]
        self.is_open = False
        self.state = 0

        self.ser = serial.Serial(PORT, 9600, timeout=0.1)

        self.ui.radioAuto.toggled.connect(self.change_mode)
        self.ui.btnOpen.clicked.connect(self.open_barrier)
        self.ui.btnClose.clicked.connect(self.close_barrier)

        self.timer = QTimer()
        self.timer.timeout.connect(self.read_sensors)
        self.timer.start(100)

        self.change_mode()
        self.update_info()
        QTimer.singleShot(2000, self.update_info)

    def change_mode(self):
        auto = self.ui.radioAuto.isChecked()
        self.ui.btnOpen.setEnabled(not auto)
        self.ui.btnClose.setEnabled(not auto)
        self.state = 0
        self.ui.statusbar.showMessage("Автоматический режим" if auto else "Ручной режим")

    def send(self, cmd):
        self.ser.write((cmd + "\n").encode())

    def open_barrier(self):
        if not self.is_open:
            self.is_open = True
            self.send("O")
            db.barrier("открыт", now())
            self.update_info()

    def close_barrier(self):
        if self.is_open:
            self.is_open = False
            self.send("C")
            db.barrier("закрыт", now())
            self.update_info()

    def read_sensors(self):
        while self.ser.in_waiting:
            line = self.ser.readline().decode(errors="ignore").strip()
            try:
                d_in, d_out = line[2:].split(",")
                self.check(int(d_in) < CAR_DIST, int(d_out) < CAR_DIST)
            except ValueError:
                pass

    def check(self, at_in, at_out):
        if not self.ui.radioAuto.isChecked():
            return

        if self.state == 0:
            if at_in:
                if db.free_spots():
                    db.add_car("авто")
                    db.car_in(db.cur.lastrowid, db.free_spots()[0], now())
                    self.state = 1
                    self.open_barrier()
                    self.ui.statusbar.showMessage("Машина заезжает")
                else:
                    self.ui.statusbar.showMessage("Мест нет, въезд запрещён")
            elif at_out and db.busy_spots():
                db.car_out(db.busy_spots()[0], now())
                self.state = 2
                self.open_barrier()
                self.ui.statusbar.showMessage("Машина выезжает")
            self.update_info()

        elif (self.state == 1 and not at_in) or (self.state == 2 and not at_out):
            self.state = 0
            QTimer.singleShot(1000, self.close_barrier)

    def update_info(self):
        free = db.count_free()
        self.ui.lblTotal.setText(str(db.count_spots()))
        self.ui.lblFree.setText(str(free))
        self.ui.lblBusy.setText(str(db.count_busy()))
        self.ui.lblOpens.setText(str(db.count_opens()))

        for label, (spot_id, busy, plate) in zip(self.spots, db.get_spots()):
            label.setText(f"Место {spot_id}\n{'занято' if busy else 'свободно'}")
            label.setStyleSheet(busy_style if busy else free_style)

        self.ui.lblBarrier.setText("Состояние: " + ("открыт" if self.is_open else "закрыт"))
        self.ui.lblBarrier.setStyleSheet("color: #8fe3a2;" if self.is_open else "color: #ff9e9e;")

        self.send("L1:Parking Lot")
        self.send(f"L2:Spaces Left: {free}" if free else "L2:MECT HET")


app = QApplication(sys.argv)
window = MainWindow()
window.show()
app.exec()

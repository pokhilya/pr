# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'untitled.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QGridLayout, QGroupBox, QHBoxLayout,
    QLabel, QMainWindow, QMenuBar, QPushButton,
    QRadioButton, QSizePolicy, QStatusBar, QVBoxLayout,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.setEnabled(True)
        MainWindow.resize(420, 677)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.centralwidget.setStyleSheet(u"#centralwidget { border-image: url(logo.jpg); }\n"
"* { font-family: \"Segoe UI\"; color: #eef4ff; }\n"
"QGroupBox { background: rgba(10, 28, 60, 170); border: 1px solid rgba(255,255,255,45); border-radius: 10px; margin-top: 0px; padding: 26px 8px 6px 8px; font-size: 13px; }\n"
"QGroupBox::title { subcontrol-origin: padding; subcontrol-position: top left; left: 12px; top: 6px; color: #9fc9ff; }\n"
"QLabel, QRadioButton { background: transparent; font-size: 13px; }\n"
"#lblFree, #lblBusy, #lblTotal, #lblOpens { font-size: 20px; font-weight: bold; }\n"
"#lblFree { color: #8fe3a2; }\n"
"#lblBusy { color: #ff9e9e; }\n"
"#lblSpot1, #lblSpot2, #lblSpot3 { background: rgba(70, 200, 120, 70); border: 1px solid rgba(140, 240, 170, 150); border-radius: 8px; min-height: 40px; }\n"
"#lblBarrier { font-size: 15px; font-weight: bold; color: #ff9e9e; }\n"
"QPushButton { min-height: 32px; border-radius: 8px; background: rgba(255,255,255,30); border: 1px solid rgba(255,255,255,90); font-size: 13px; }\n"
"QPushButton:hover { ba"
                        "ckground: rgba(255,255,255,60); }\n"
"QPushButton:disabled { color: rgba(255,255,255,90); border-color: rgba(255,255,255,40); }")
        self.gridLayout_2 = QGridLayout(self.centralwidget)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.gridLayout_2.setContentsMargins(14, 14, 14, 14)
        self.groupMode = QGroupBox(self.centralwidget)
        self.groupMode.setObjectName(u"groupMode")
        self.horizontalLayout = QHBoxLayout(self.groupMode)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.radioAuto = QRadioButton(self.groupMode)
        self.radioAuto.setObjectName(u"radioAuto")
        self.radioAuto.setChecked(True)

        self.horizontalLayout.addWidget(self.radioAuto)

        self.radioManual = QRadioButton(self.groupMode)
        self.radioManual.setObjectName(u"radioManual")

        self.horizontalLayout.addWidget(self.radioManual)


        self.gridLayout_2.addWidget(self.groupMode, 0, 0, 1, 1)

        self.groupInfo = QGroupBox(self.centralwidget)
        self.groupInfo.setObjectName(u"groupInfo")
        self.gridLayout = QGridLayout(self.groupInfo)
        self.gridLayout.setObjectName(u"gridLayout")
        self.lblFreeText = QLabel(self.groupInfo)
        self.lblFreeText.setObjectName(u"lblFreeText")

        self.gridLayout.addWidget(self.lblFreeText, 0, 0, 1, 1)

        self.lblFree = QLabel(self.groupInfo)
        self.lblFree.setObjectName(u"lblFree")
        self.lblFree.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout.addWidget(self.lblFree, 0, 1, 1, 1)

        self.lblBusyText = QLabel(self.groupInfo)
        self.lblBusyText.setObjectName(u"lblBusyText")

        self.gridLayout.addWidget(self.lblBusyText, 1, 0, 1, 1)

        self.lblBusy = QLabel(self.groupInfo)
        self.lblBusy.setObjectName(u"lblBusy")
        self.lblBusy.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout.addWidget(self.lblBusy, 1, 1, 1, 1)

        self.lblTotalText = QLabel(self.groupInfo)
        self.lblTotalText.setObjectName(u"lblTotalText")

        self.gridLayout.addWidget(self.lblTotalText, 2, 0, 1, 1)

        self.lblTotal = QLabel(self.groupInfo)
        self.lblTotal.setObjectName(u"lblTotal")
        self.lblTotal.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout.addWidget(self.lblTotal, 2, 1, 1, 1)

        self.lblOpensText = QLabel(self.groupInfo)
        self.lblOpensText.setObjectName(u"lblOpensText")

        self.gridLayout.addWidget(self.lblOpensText, 3, 0, 1, 1)

        self.lblOpens = QLabel(self.groupInfo)
        self.lblOpens.setObjectName(u"lblOpens")
        self.lblOpens.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout.addWidget(self.lblOpens, 3, 1, 1, 1)


        self.gridLayout_2.addWidget(self.groupInfo, 1, 0, 1, 1)

        self.groupSpots = QGroupBox(self.centralwidget)
        self.groupSpots.setObjectName(u"groupSpots")
        self.horizontalLayout_2 = QHBoxLayout(self.groupSpots)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.lblSpot1 = QLabel(self.groupSpots)
        self.lblSpot1.setObjectName(u"lblSpot1")
        self.lblSpot1.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_2.addWidget(self.lblSpot1)

        self.lblSpot2 = QLabel(self.groupSpots)
        self.lblSpot2.setObjectName(u"lblSpot2")
        self.lblSpot2.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_2.addWidget(self.lblSpot2)

        self.lblSpot3 = QLabel(self.groupSpots)
        self.lblSpot3.setObjectName(u"lblSpot3")
        self.lblSpot3.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_2.addWidget(self.lblSpot3)


        self.gridLayout_2.addWidget(self.groupSpots, 2, 0, 1, 1)

        self.groupBarrier = QGroupBox(self.centralwidget)
        self.groupBarrier.setObjectName(u"groupBarrier")
        self.verticalLayout_2 = QVBoxLayout(self.groupBarrier)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.lblBarrier = QLabel(self.groupBarrier)
        self.lblBarrier.setObjectName(u"lblBarrier")
        self.lblBarrier.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_2.addWidget(self.lblBarrier)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.btnOpen = QPushButton(self.groupBarrier)
        self.btnOpen.setObjectName(u"btnOpen")

        self.horizontalLayout_3.addWidget(self.btnOpen)

        self.btnClose = QPushButton(self.groupBarrier)
        self.btnClose.setObjectName(u"btnClose")

        self.horizontalLayout_3.addWidget(self.btnClose)


        self.verticalLayout_2.addLayout(self.horizontalLayout_3)


        self.gridLayout_2.addWidget(self.groupBarrier, 3, 0, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"\u0410\u0432\u0442\u043e\u043c\u0430\u0442\u0438\u0447\u0435\u0441\u043a\u0430\u044f \u043f\u0430\u0440\u043a\u043e\u0432\u043a\u0430", None))
        self.groupMode.setTitle(QCoreApplication.translate("MainWindow", u"\u0420\u0435\u0436\u0438\u043c \u0440\u0430\u0431\u043e\u0442\u044b", None))
        self.radioAuto.setText(QCoreApplication.translate("MainWindow", u"\u0410\u0432\u0442\u043e\u043c\u0430\u0442\u0438\u0447\u0435\u0441\u043a\u0438\u0439", None))
        self.radioManual.setText(QCoreApplication.translate("MainWindow", u"\u0420\u0443\u0447\u043d\u043e\u0439", None))
        self.groupInfo.setTitle(QCoreApplication.translate("MainWindow", u"\u0418\u043d\u0444\u043e\u0440\u043c\u0430\u0446\u0438\u044f", None))
        self.lblFreeText.setText(QCoreApplication.translate("MainWindow", u"\u0421\u0432\u043e\u0431\u043e\u0434\u043d\u043e \u043c\u0435\u0441\u0442:", None))
        self.lblFree.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.lblBusyText.setText(QCoreApplication.translate("MainWindow", u"\u0417\u0430\u043d\u044f\u0442\u043e \u043c\u0435\u0441\u0442:", None))
        self.lblBusy.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.lblTotalText.setText(QCoreApplication.translate("MainWindow", u"\u0412\u0441\u0435\u0433\u043e \u043c\u0435\u0441\u0442:", None))
        self.lblTotal.setText(QCoreApplication.translate("MainWindow", u"3", None))
        self.lblOpensText.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0442\u043a\u0440\u044b\u0442\u0438\u0439 \u0448\u043b\u0430\u0433\u0431\u0430\u0443\u043c\u0430:", None))
        self.lblOpens.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.groupSpots.setTitle(QCoreApplication.translate("MainWindow", u"\u041c\u0435\u0441\u0442\u0430", None))
        self.lblSpot1.setText(QCoreApplication.translate("MainWindow", u"\u041c\u0435\u0441\u0442\u043e 1", None))
        self.lblSpot2.setText(QCoreApplication.translate("MainWindow", u"\u041c\u0435\u0441\u0442\u043e 2", None))
        self.lblSpot3.setText(QCoreApplication.translate("MainWindow", u"\u041c\u0435\u0441\u0442\u043e 3", None))
        self.groupBarrier.setTitle(QCoreApplication.translate("MainWindow", u"\u0428\u043b\u0430\u0433\u0431\u0430\u0443\u043c", None))
        self.lblBarrier.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0441\u0442\u043e\u044f\u043d\u0438\u0435: \u0437\u0430\u043a\u0440\u044b\u0442", None))
        self.btnOpen.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0442\u043a\u0440\u044b\u0442\u044c", None))
        self.btnClose.setText(QCoreApplication.translate("MainWindow", u"\u0417\u0430\u043a\u0440\u044b\u0442\u044c", None))
    # retranslateUi


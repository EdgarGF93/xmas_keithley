# This Python file uses the following encoding: utf-8

import sys
from PyQt5 import QtWidgets
from modules_qt.main_window import Ui_MainWindow

class MainWindow(QtWidgets.QMainWindow, Ui_MainWindow):

    def __init__(self, obj=None, *args, **kwargs):
        super(MainWindow, self).__init__(*args, **kwargs)
        self.setupUi(self)
    
app = QtWidgets.QApplication(sys.argv)
main_window = MainWindow()

main_window.show()


app.exec()
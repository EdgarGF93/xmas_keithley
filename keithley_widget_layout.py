from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QPushButton, QGridLayout, QListWidget, QTableWidget, QLabel, QComboBox, QCheckBox, QLineEdit, QDoubleSpinBox, QPlainTextEdit, QTabWidget
from PyQt5.QtCore import QTimer, QSize
from PyQt5.QtGui import QIcon

from modules_qt import lineedit_methods as le
from modules_qt import combobox_methods as cb
from modules_qt import listwidget_methods as lt
from modules_qt import table_methods as tm
from modules_qt import graph_methods as gm

from os.path import join, dirname, exists
import sys

from keithley_xmas import KeithleyXMaS

GLOBAL_PATH = dirname(dirname(__file__))

class GUIPyX_Window(QMainWindow):
    def __init__(self, *args):
        QMainWindow.__init__(self, *args)
        # self._build_menubar()
        self._guiwidget = GUIKeithlet_Widget()
        self.setCentralWidget(self._guiwidget)
        self.setWindowTitle("Keithley_XMaS")

        # app_icon = QIcon()
        # app_icon.addFile(join(GLOBAL_PATH_QT, "pyxscat_icon.png"), QSize(256,256))
        # self.setWindowIcon(app_icon)


class GUIKeithley_Widget_layout(QWidget):

    def __init__(self, *args):
        QMainWindow.__init__(self, *args)
        self._build()

    def _write_output(self, cmd='Testing PyXScat...'):
        pass
        # try:
        #     self.plaintext_output.appendPlainText(str(cmd))
        # except:
        #     self.plaintext_output.appendPlainText(ERROR_OUTPUT)

    def _build(self):
        # Build the global widget, which is a Grid
        self.gridlayout = QGridLayout()
        self.setLayout(self.gridlayout)
        self.gridlayout.setColumnStretch(1,1)
        self.gridlayout.setColumnStretch(2,3)

        self.grid_left = QGridLayout()
        self.grid_right = QGridLayout()

        self.tab_widget_left = QTabWidget()
        self.tab_widget_right = QTabWidget()

        
        self.button_2 = QPushButton("Hola que tal")

        self.gridlayout.addLayout(self.grid_left, 1, 1)
        self.gridlayout.addLayout(self.grid_right, 1, 2)

        self.grid_left.addWidget(self.tab_widget_left, 1, 1)
        self.grid_right.addWidget(self.tab_widget_right, 1, 1)

        self.widget_left_main = QWidget()
        self.widget_left_second = QWidget()
        self.widget_right_main = QWidget()
        self.widget_right_second = QWidget()

        self.tab_widget_left.addTab(self.widget_left_main, "Data")
        self.tab_widget_left.addTab(self.widget_left_second, "Second_left")
        self.tab_widget_right.addTab(self.widget_right_main, "Main_right")
        self.tab_widget_right.addTab(self.widget_right_second, "Second_right")

        self.grid_main_left = QGridLayout()
        self.widget_left_main.setLayout(self.grid_main_left)

        self.grid_input_data = QGridLayout()
        self.grid_files = QGridLayout()
        self.grid_main_left.addLayout(self.grid_input_data,1,1)
        self.grid_main_left.addLayout(self.grid_files,2,1)
        
        # Grid for input data
        self.grid_input_text = QGridLayout()
        self.grid_input_button = QGridLayout()

        self.grid_input_data.addLayout(self.grid_input_text,1,1)
        self.grid_input_data.addLayout(self.grid_input_button,1,2)

        self.grid_input_main = QGridLayout()
        self.grid_input_channels = QGridLayout()

        self.grid_input_text.addLayout(self.grid_input_main,1,1)
        self.grid_input_text.addLayout(self.grid_input_channels,2,1)

        self.label_address = QLabel("Address")
        self.lineedit_address = QLineEdit("ASRL4:INSTR")
        self.button_connect = QPushButton("Connect")
        self.label_main_dir = QLabel("Main directory")
        self.lineedit_maindir = QLineEdit("")
        self.button_pick_maindir = QPushButton("Pick")

        self.grid_input_main.addWidget(self.label_address,1,1)
        self.grid_input_main.addWidget(self.lineedit_address,1,2)
        self.grid_input_main.addWidget(self.button_connect,1,3)
        self.grid_input_main.addWidget(self.label_main_dir,2,1)
        self.grid_input_main.addWidget(self.lineedit_maindir,2,2)
        self.grid_input_main.addWidget(self.button_pick_maindir,2,3)


        self.label_cha = QLabel("Name ChA")
        self.label_chb = QLabel("Name ChB")
        self.lineedit_cha = QLineEdit("a")
        self.lineedit_chb = QLineEdit("b")

        self.grid_input_channels.addWidget(self.label_cha,1,1)
        self.grid_input_channels.addWidget(self.lineedit_cha,1,2)
        self.grid_input_channels.addWidget(self.label_chb,1,3)
        self.grid_input_channels.addWidget(self.lineedit_chb,1,4)

        self.label_listfiles = QLabel("Data files from Keithley")

        self.list_files = QListWidget()

        self.grid_files.addWidget(self.label_listfiles,1,1)
        self.grid_files.addWidget(self.list_files,2,1)






class GUIKeithlet_Widget(GUIKeithley_Widget_layout):

    def __init__(self):
        super(GUIKeithlet_Widget, self).__init__()

        # Splash screen
        # pixmap = QPixmap(join(GLOBAL_PATH_QT, 'pyxscat_logo_thumb.png'))
        # splash = QSplashScreen(pixmap)
        # splash.show()
        # splash.finish(self)

        # Declare instance for Integrator class
        self._integrator = None

        # Initialize attributes and callbacks
        self.init_callbacks()        
        # self.init_attributes()
        # self.update_setup_info()
        # self.update_lims_ticks(text=DEFAULT_UNIT)

    def init_callbacks(self):

        self.lineedit_address.returnPressed.connect(
            self.update_address,
            )

        self.lineedit_maindir.returnPressed.connect(
            self.update_maindir,
            )

        self.button_connect.clicked.connect(
            self._connect,
        )

    def update_address(self, address_text=str()) -> None:
        """
            Take the main directory from lineedit and update the main attribute
        """
        if address_text:
            le.substitute(
                lineedit=self.lineedit_address,
                new_text=address_text,
            )
        else:
            address_text = le.text(self.lineedit_address).strip()

        # Get the main directory
        if address_text:
            try:
                self._address = address_text

            except:
                self._address = ''
                # self._write_output(MSG_MAIN_DIRECTORY_ERROR)
        else:
            self._address = ''
            pass


    def update_maindir(self, main_dir_text=str()) -> None:
        """
            Take the main directory from lineedit and update the main attribute
        """
        if main_dir_text:
            le.substitute(
                lineedit=self.lineedit_maindir,
                new_text=main_dir_text,
            )
        else:
            main_dir_text = le.text(self.lineedit_maindir).strip()

        # Get the main directory
        if main_dir_text:
            try:
                if exists(main_dir_text):
                    self._main_directory = main_dir_text
                    # self._write_output(MSG_MAIN_DIRECTORY)
                    # self._write_output(f"New main directory: {self._main_directory}")

                else:
                    self._main_directory = ''
                    # self._write_output(MSG_MAIN_DIRECTORY_ERROR)

            except:
                self._main_directory = ''
                # self._write_output(MSG_MAIN_DIRECTORY_ERROR)
        else:
            self._main_directory = ''
            pass

    def _connect(self):
        """
            Tries to connect with the machine using the input address and main directory
        """
        try:
            address = le.text(self.lineedit_address)
        except:
            return
        
        try:
            name_a = le.text(self.lineedit_cha)
        except:
            name_b = 'a'

        try:
            name_b = le.text(self.lineedit_chb)
        except:
            name_b = 'b'

        if address and self._main_directory:

            try:
                self.k = KeithleyXMaS(
                    address=self._address,
                    main_dir=self._main_directory,
                    name_a=name_a,
                    name_b=name_b
                )
            except:
                return

        


if __name__ == '__main__':
    app = QApplication(sys.argv)

    main_window = GUIPyX_Window()
    main_window.show()
    app.exec_()
from modules_dash import *
from datetime import datetime
from keithley_xmas import KeithleyXMaS
from os.path import exists, join
import time


class DashApp():
    def __init__(self) -> None:

        # Initialize app and theme
        self.app = Dash(
            __name__, 
            external_stylesheets=[dbc.themes.BOOTSTRAP],
            meta_tags=[{'name': 'viewport', 'content': 'width=device-width, initial-scale=1'}],
            suppress_callback_exceptions=True,
            )

        self.dcc_interval = dcc.Interval(
            id='interval-component', 
            interval= 1 * 1000, 
            n_intervals=0,
        )

        self.k = None

        self.app.callback(
            Output('latest-timestamp', 'children'),
            Input('interval-component', 'n_intervals'),
        )(self.update_time)

        self.app.callback(
            Output('title_a', 'children'),
            Output('channel_a', 'data'),
            Input('input_a', 'value'),
        )(self.update_title_a)

        self.app.callback(
            Output('title_b', 'children'),
            Output('channel_b', 'data'),
            Input('input_b', 'value'),
        )(self.update_b)

        self.app.callback(
            Output('maindir_check', 'children'),
            Output('memory-folder', 'data'),
            Input('input_folder', 'value'),
        )(self.update_maindir_check)

        self.app.callback(
            Output('address_check', 'children'),
            Input('input_address', 'value'),
        )(self.update_address_check)

        self.app.callback(
            Output('label_va', 'children'),
            Input('current_v_a', 'data'),
        )(self.update_label_va)

        self.app.callback(
            Output('label_vb', 'children'),
            Input('current_v_b', 'data'),
        )(self.update_label_vb)

        self.app.callback(
            Output('label_ia', 'children'),
            Input('current_i_a', 'data'),
        )(self.update_label_ia)

        self.app.callback(
            Output('label_ib', 'children'),
            Input('current_i_b', 'data'),
        )(self.update_label_ib)


        self.app.callback(
            Output('keithley', 'data'),
            Input('switch-start', 'on'),
            Input('memory-folder', 'data'),
            Input('input_address', 'value'),
            Input('input_a', 'value'),
            Input('input_b', 'value'),
        )(self.create_keithley)

        self.app.callback(
            Output('current_v_a', 'data'),
            Output('current_i_a', 'data'),
            Input('switch-start', 'on'),
            Input('keithley', 'data'),
            Input('interval-component', 'n_intervals'),
        )(self.get_values_a)

        self.app.callback(
            Output('current_v_b', 'data'),
            Output('current_i_b', 'data'),
            Input('switch-start', 'on'),
            Input('keithley', 'data'),
            Input('interval-component', 'n_intervals'),
        )(self.get_values_b)



        self.layout()


    def update_time(self, interval):
        """
        Update the clock in the Dash every interval
        """
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def update_title_a(self, name):
        """
        Update the label and memmory for the channel A
        """
        return f"Channel A: {name}", name

    def update_b(self, name):
        """
        Update the label and memory for the channel B
        """
        return f"Channel B: {name}", name

    def update_maindir_check(self, input_folder):
        """
        Change the label if the input main directory exists
        """
        if exists(input_folder):
            return f"The folder path is correct.✅", input_folder
        else:
            return f"No folder exists with this path.❌", ''

    def update_address_check(self, address):
        """
        Change the label if the input main directory exists
        """
        import pyvisa
        if address in pyvisa.ResourceManager().list_resources():
            return f"Detected address.✅", address
        else:
            return f"The address is wrong.❌", ''

    def update_label_va(self, voltage):
        """
        Update the lecture of V
        """
        if voltage:
            return f"V (ChA): {voltage}"
        else:
            return no_update

    def update_label_vb(self, voltage):
        """
        Update the lecture of V
        """
        if voltage:
            return f"V (ChB): {voltage}"
        else:
            return no_update

    def update_label_ia(self, voltage):
        """
        Update the lecture of V
        """
        if voltage:
            return f"I (ChA): {voltage}"
        else:
            return no_update

    def update_label_ib(self, voltage):
        """
        Update the lecture of V
        """
        if voltage:
            return f"I (ChB): {voltage}"
        else:
            return no_update



    def create_keithley(self, start, maindir, address, channel_a, channel_b):
        """
        Create the instance of class keithley_xmas the label and memory for the channel B
        """
        if start:
            self.k = KeithleyXMaS(address=address, main_dir=maindir, name_a=channel_a, name_b=channel_b)
            return True
        else:
            return None

    # def get_values(self, start, k, interval):
    #     """
    #     Take the voltages and currents from both channels
    #     """
    #     if start and k:
    #         try:
    #             return self.k.get_v('a'), self.k.get_v('b'), self.k.get_i('a'), self.k.get_i('b'), 
    #         except:
    #             return no_update, no_update, no_update, no_update
    #     else:
    #         return no_update, no_update, no_update, no_update

    def get_values_a(self, start, k, interval):
        """
        Take the voltages and currents from both channels
        """
        if start and k:
            try:
                i_a, v_a = self.get_iv_a()
                return v_a , i_a
            except:
                return no_update, no_update
        else:
            return no_update, no_update

    def get_values_b(self, start, k, interval):
        """
        Take the voltages and currents from both channels
        """
        if start and k:
            try:
                i_b, v_b = self.get_iv_b()
                return v_b, i_b
            except:
                return no_update, no_update
        else:
            return no_update, no_update


    def get_iv_a(self):
        try:
            i_a, v_a = self.k.get_iv('a')
            return i_a, v_a
        except:
            time.sleep(0.1)

    def get_iv_b(self):
        try:
            i_b, v_b = self.k.get_iv('b')
            return i_b, v_b
        except:
            time.sleep(0.1)

    # def get_v_b(self):
    #     try:
    #         return self.k.get_v('b')
    #     except:
    #         time.sleep(0.1)
    # def get_v_a(self):
    #     try:
    #         return self.k.get_v('a')
    #     except:
    #         return 

    # def get_v_b(self):
    #     try:
    #         return self.k.get_v('b')
    #     except:
    #         pass

    # def get_i_a(self):
    #     try:
    #         return self.k.get_i('a')
    #     except:
    #         pass

    # def get_i_b(self):
    #     try:
    #         return self.k.get_i('b')
    #     except:
    #         pass



    # def get_v_b(self):
    #     while True:
    #         try:
    #             return self.k.get_v('b')
    #         except:
    #             pass

    # def get_i_a(self):
    #     while True:
    #         try:
    #             return self.k.get_i('a')
    #         except:
    #             pass

    # def get_i_b(self):
    #     while True:
    #         try:
    #             return self.k.get_i('b')
    #         except:
    #             pass




# @app.callback(
#     Output('current_v_a', 'data'),
#     Input('switch-start', 'on'),
#     Input('keithley', 'data'),
#     Input('interval-component', 'n_intervals'),
# )
# def get_voltage_a(start, k, interval):
#     """
#     Take the voltage from channel A every second
#     """
#     if start and k:
#         return k.get_v('a')
#     else:
#         return no_update

# @app.callback(
#     Output('current_v_b', 'data'),
#     Input('switch-start', 'on'),
#     Input('keithley', 'data'),
#     Input('interval-component', 'n_intervals'),
# )
# def get_voltage_b(start, k, interval):
#     """
#     Take the voltage from channel B every second
#     """
#     if start and k:
#         return k.get_v('b')
#     else:
#         return no_update



# @app.callback(
#     Output('current_i_a', 'data'),
#     Input('switch-start', 'on'),
#     Input('keithley', 'data'),
#     Input('interval-component', 'n_intervals'),
# )
# def get_current_a(start, k, interval):
#     """
#     Take the current from channel A every second
#     """
#     if start and k:
#         return k.get_i('a')
#     else:
#         return no_update

# @app.callback(
#     Output('current_i_b', 'data'),
#     Input('switch-start', 'on'),
#     Input('keithley', 'data'),
#     Input('interval-component', 'n_intervals'),
# )
# def get_current_b(start, k, interval):
#     """
#     Take the current from channel B every second
#     """
#     if start and k:
#         return k.get_i('b')
#     else:
#         return no_update
    def layout(self):
        self.app.layout = html.Div(
    [
        html.Div(
            [
                dcc.Store(id='channel_a'),
                dcc.Store(id='channel_b'),
                dcc.Store(id='memory-folder'),
                dcc.Store(id='keithley'),
                dcc.Store(id='current_v_a'),
                dcc.Store(id='current_v_b'),
                dcc.Store(id='current_i_a'),
                dcc.Store(id='current_i_b'),

                

                self.dcc_interval,
                html.Br(style={"line-height": "1"}),
                header,
                tabs,
            ],
        ),
    ],
    style={
        'backgroundColor':colors_2['background'],
        'background-size':'120%',
        'width': '100%',
        'height': '150vh',
    },
)




if __name__ == '__main__':
    dashapp = DashApp()
    dashapp.app.run_server(debug=True)
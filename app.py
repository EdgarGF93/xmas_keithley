from modules_dash import *
from datetime import datetime
from keithley_xmas import KeithleyXMaS
from os.path import exists, join

app = Dash(
    __name__,
    external_stylesheets=[dbc.themes.BOOTSTRAP],
    meta_tags=[{'name': 'viewport', 'content': 'width=device-width, initial-scale=1'}],
    suppress_callback_exceptions=True,
)

dcc_interval = dcc.Interval(
    id='interval-component', 
    interval= 1 * 1000, 
    n_intervals=0,
)


@app.callback(
    Output('latest-timestamp', 'children'),
    Input('interval-component', 'n_intervals'),
)
def update_time(interval):
    """
    Update the clock in the Dash every interval
    """
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

@app.callback(
    Output('title_a', 'children'),
    Output('channel_a', 'data'),
    Input('input_a', 'value'),
)
def update_title_a(name):
    """
    Update the label and memmory for the channel A
    """
    return f"Channel A: {name}", name

@app.callback(
    Output('title_b', 'children'),
    Output('channel_b', 'data'),
    Input('input_b', 'value'),
)
def update_b(name):
    """
    Update the label and memory for the channel B
    """
    return f"Channel B: {name}", name


@app.callback(
    Output('maindir_check', 'children'),
    Output('memory-folder', 'data'),
    Input('input_folder', 'value'),
)
def update_maindir_check(input_folder):
    """
    Change the label if the input main directory exists
    """
    if exists(input_folder):
        return f"The folder path is correct.✅", input_folder
    else:
        return f"No folder exists with this path.❌", ''


@app.callback(
    Output('address_check', 'children'),
    Input('input_address', 'value'),
)
def update_address_check(address):
    """
    Change the label if the input main directory exists
    """
    import pyvisa
    if address in pyvisa.ResourceManager().list_resources():
        return f"Detected address.✅", address
    else:
        return f"The address is wrong.❌", ''

@app.callback(
    Output('label_v', 'children'),
    Input('current_v_a', 'data'),
)
def update_label_v(voltage):
    """
    Update the lecture of V
    """
    if voltage:
        return f"V (ChA): {voltage}"
    else:
        return no_update



@app.callback(
    Output('keithley', 'data'),
    Input('switch-start', 'on'),
    Input('memory-folder', 'data'),
    Input('input_address', 'value'),
    Input('input_a', 'value'),
    Input('input_b', 'value'),
)
def create_keithley(start, maindir, address, channel_a, channel_b):
    """
    Create the instance of class keithley_xmas the label and memory for the channel B
    """
    if start:
        print('vamos')
        return KeithleyXMaS(address=address, main_dir=maindir, name_a=channel_a, name_b=channel_b)
        # except:
        #     return None
    else:
        return None


# @app.callback(
#     Output('current_v_a', 'data'),
#     Output('current_v_b', 'data'),
#     Output('current_i_a', 'data'),
#     Output('current_i_b', 'data'),
#     Input('switch-start', 'on'),
#     Input('keithley', 'data'),
#     Input('interval-component', 'n_intervals'),
# )
# def get_values(start, k, interval):
#     """
#     Take the voltages and currents from both channels
#     """
#     print(k)
#     if start and k:
#         return k.get_v('a'), k.get_v('b'), k.get_i('a'), k.get_i('b'), 
#     else:
#         return no_update, no_update, no_update, no_update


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


app.layout = html.Div(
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

                

                dcc_interval,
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
    app.run_server(debug=True)
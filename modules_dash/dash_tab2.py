from dash import html
from dash import dcc, html
import dash_daq as daq
from .styles import colors_2


button_style = {
    'background-color': 'white',
    'color': 'white',
    'height': '50px',
    'width': '200px',
    'font-style': 'bold',
}

enterfolder = html.Div(
    style={'color':colors_2['text'], 'font-size':25, 'font-family':'Arial',},
    children=['Type the folder where the text files will be stored.'],
)

enteraddress = html.Div(
    style={'color':colors_2['text'], 'font-size':25, 'font-family':'Arial',},
    children=['Type the address (Serial/USB) of the Source Meter.'],
)

enter_a = html.Div(
    style={'color':colors_2['text'], 'font-size':25, 'font-family':'Arial',},
    children=['Type the name of channel A.'],
)

enter_b = html.Div(
    style={'color':colors_2['text'], 'font-size':25, 'font-family':'Arial',},
    children=['Type the name of Channel B.'],
)

startlivedata = html.Div(
    style={'color':colors_2['text'], 'font-size':35, 'font-family':'Arial','font-style':'italic',},
    children=['\u2192 Click to start taking data. / Click to stop. \u2190'],
)

input_folder = dcc.Input(
    id='input_folder',
    value=r'C:\Users\opd28\Documents\kk2',
    type='text',
    style={
        'width':'30%',
        'text-align':'center',
    },
    debounce=True,
)

input_address = dcc.Input(
    id='input_address',
    value=r'ASRL4::INSTR',
    type='text',
    style={
        'width':'30%',
        'text-align':'center',
    },
    debounce=True,
)

input_a = dcc.Input(
    id='input_a',
    value='a',
    type='text',
    style={
        'width':'30%',
        'text-align':'center',
    },
    debounce=True,
)

input_b = dcc.Input(
    id='input_b',
    value='b',
    type='text',
    style={
        'width':'30%',
        'text-align':'center',
    },
    debounce=True,
)

address_check = html.Label(
    id='address_check',
    style={
        'color':colors_2['text'],
    }
)

maindir_check = html.Label(
    id='maindir_check',
    style={
        'color':colors_2['text'],
    }
)

address_check = html.Label(
    id='address_check',
    style={
        'color':colors_2['text'],
    }
)


switch_start = daq.BooleanSwitch(
    id='switch-start',
    on=False,
    color='green',
)

tab2 = html.Div(
    style={
        'backgroundColor':colors_2['cell'],
        'border-radius': '6px',
        'text-align':'center',
        'margin-top':10,
        'margin-left':'auto',
        'margin-right':'auto',
        'width':'50%'
        },
    children=[
        html.Div(
            style={
                },
            children=[
                html.Br(),
                enterfolder,
                maindir_check,
                html.Br(),
                input_folder,
                html.Br(),
                html.Br(),
                enteraddress,
                address_check,
                html.Br(),
                input_address,
                html.Br(),
                html.Br(),
                enter_a,
                input_a,
                html.Br(),
                html.Br(),
                enter_b,
                input_b,
                html.Br(),
                html.Br(),
                startlivedata,
                switch_start,
                html.Br(),                
            ]
        )
    ])
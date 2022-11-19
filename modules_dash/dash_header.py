from dash import html, dcc
from .styles import *
import dash_bootstrap_components as dbc
from .dash_tab1 import tab1
from .dash_tab2 import tab2

h1_title = html.H1(
    id='live_title', 
    children=['Keithley 2612B - XMaS'], 
    style={
        'color':colors_2['text'], 
        'font-style':'italic', 
        'font-size':25,
    },
)

title_a = html.H1(
    id='title_a', 
    style={
        'color':colors_2['text'], 
        'font-style':'italic', 
        'font-size':25,
    },
)

title_b = html.H1(
    id='title_b', 
    style={
        'color':colors_2['text'], 
        'font-style':'italic', 
        'font-size':25,
    },
)


h2_time = html.H2(
    id='latest-timestamp', 
    style={
        'color':colors_2['text'],
        'font-size':20,
    },
)


header_row1 = dbc.Row(
    style={
        'margin-left':50, 
        'margin-right':50,
        'backgroundColor':colors_2['cell'],
    },
    children=
        [
            dbc.Col(
                h1_title, 
                width=3,
                style={'text-align':'left'}
            ),

            dbc.Col(
                title_a, 
                width=3,
                style={'text-align':'center'}
            ),

            dbc.Col(
                title_b,
                width=3,
                style={'text-align':'center'},
            ),

            dbc.Col(
                h2_time,
                width=3,
                style={'text-align':'right'},
            ),


    ]
)

tabs = dcc.Tabs(
    id='tabs', 
    value='tab_2', 
    children=[

        dcc.Tab(
            id='tab1',
            label='Live Data', 
            value='tab_1', 
            style=tab_style, 
            selected_style=tab_selected_style,
            children=[tab1],
        ),

        dcc.Tab(
            id='tab2',
            label='Address and channels', 
            value='tab_2',
            style=tab_style, 
            selected_style=tab_selected_style,
            children=[tab2],
        ),


    ],
    style=tabs_styles,
)

tab_row = dbc.Row(
    style={
        'backgroundColor':colors_2['background'],
        'border-radius': '6px',
        'margin-left':50,
        'margin-right':50,
        'width':'95%',
        'height':'100vh',
        'text-align':'center',
    },
    children=[
        dbc.Col(
            tabs,
            style={
                'border-radius': '6px',
                },
        ),
    ],
)

header = html.Div(
    style={
        'margin-left':20,
        'margin-right':20,
        'backgroundColor':colors_2['cell'],
        'border-radius': '6px',
        },
    children=
    [
        header_row1,
    ]
)

tabs = html.Div(
    style={
        'margin-left':20,
        'margin-right':20,
        'margin-top':10,
        'backgroundColor':colors_2['background'],
        'border-radius': '6px',
        },
    children=
    [
        tab_row,
    ]
)
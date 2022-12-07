from dash import html
from dash import dcc, html, dash_table
import dash_bootstrap_components as dbc
from .styles import colors_2

# input_zmin = dcc.Input(
#     id='input_zmin',
#     type='number',
#     style={
#         'width':'20%',
#         'color':'white',
#         'backgroundColor':'black',
#         }, 
#     debounce=True,
# )

# input_zmax = dcc.Input(
#     id='input_zmax',
#     type='number',
#     style={
#         'width':'20%',
#         'color':'white',
#         'backgroundColor':'black',
#         }, 
#     debounce=True,
# )


# input_contrast = html.Div(
#     style={
#         'width':'50%',
#         'text-align':'center',
#         'margin-left':'auto',
#         'margin-right':'auto',
#         'margin-top':10,
#         'margin-bottom':10,
#         'color':'white',
#         'backgroundColor':colors_2['cell'],
#         },
#     children=
#     [
#         input_zmin,
#         input_zmax,
#     ],
# )


# dropdown_integrations = html.Div(
#     style={
#         'width':'100%',
#         'text-align':'center',
#         'margin-left':'auto',
#         'margin-right':'auto',
#         'margin-top':10,
#         'margin-bottom':10,
#         'backgroundColor':colors_2['cell'],
#         'color':'white',
#         },
#     children=
#     [
#         dcc.Dropdown(
#             options=
#             [
#                 {
#                     "label": html.Div(
#                         [
#                             html.Div(".full", style={
#                                 'font-size': 15, 
#                                 # 'padding-left': 10,
#                             }),
#                         ], style={'display': 'flex', 'align-items': 'center', 'justify-content': 'center'}
#                     ),
#                     "value": "full",
#                 },

#                 {
#                     "label": html.Div(
#                         [
#                             html.Div(".complete", style={
#                                 'font-size': 15, 
#                                 # 'padding-left': 10,
#                                 }),
#                         ], style={'display': 'flex', 'align-items': 'center', 'justify-content': 'center'}
#                     ),
#                     "value": "complete",
#                 },

#                 {
#                     "label": html.Div(
#                         [
#                             html.Div("oop", style={
#                                 'font-size': 15, 
#                                 # 'padding-left': 10,
#                                 }),
#                         ], style={'display': 'flex', 'align-items': 'center', 'justify-content': 'center'}
#                     ),
#                     "value": "oop",
#                 },
#                 {
#                     "label": html.Div(
#                         [
#                             html.Div("ip", style={'font-size': 15, 'padding-left': 10}),
#                         ], style={'display': 'flex', 'align-items': 'center', 'justify-content': 'center'}
#                     ),
#                     "value": "ip",
#                 },
#             ],
#             value=['complete', 'oop'],
#             id='dd_integrations',
#             multi=True,
#             style={
#                 'width':'100%',
#                 'text-align':'center',
#                 'margin-left':'auto',
#                 'margin-right':'auto',
#                 'backgroundColor':colors_2['cell'],
#                 'color':'white',   
#             },
#         )
#     ],
# )


table = dash_table.DataTable(
    id='datatable_partial',
    style_data={
        'whiteSpace': 'normal',
        'height': 'auto',
        'lineHeight': '15px',
    },
    style_cell={
        'overflow': 'hidden',
        'textOverflow': 'ellipsis',
        'font_size': '12px',
        'fontWeight': 'bold',
        'color': 'black',
        'textAlign': 'left'
    },
    style_data_conditional=[
        {
            'if': {'row_index': 'odd'},
            'backgroundColor': 'rgb(220, 220, 220)',
            
        }
    ],
    style_header={
        'backgroundColor': 'rgb(210, 210, 210)',
        'fontWeight': 'bold',
        'color':'black',
    },
    columns=[
        {'name': 'Index', 'id': 'Index'},
        {'name': 'Date', 'id': 'Date'},
        {'name': 'Epoch', 'id': 'Epoch'},
        {'name': 'Folder', 'id': 'Folder'},
        {'name': 'Filename', 'id': 'Filename'},
        {'name': 'Monitor', 'id': 'Monitor'},
        {'name': 'Exposition', 'id': 'Exposition'},
        {'name': 'Pitch', 'id': 'Pitch'},
        {'name': 'Current', 'id': 'Current'},
    ],
    hidden_columns=['Date','Epoch','Folder','Monitor','Exposition','Pitch', 'Current'],
    sort_action="native",
    page_current=0,
    page_size=10,
    fixed_columns={'headers': True, 'data':0},
    fill_width=True,
    
)


graph_pattern = dcc.Graph(
    id='pattern',
    figure={
    },
    style={
        'backgroundColor':colors_2['cell'],
        'border-radius': '6px',
        # 'height':'90vh',
    },
)

graph_chart = dcc.Graph(
    id='integration_chart',
    figure={
    },
    style={
        'backgroundColor':colors_2['cell'],
        'border-radius': '6px',
        # 'height':'90vh',
    },
)

label_va = html.Label(
    id='label_va',
    children='Hola V',
    style={
        'color':colors_2['text'],
    }
)

label_vb = html.Label(
    id='label_vb',
    children='Hola V',
    style={
        'color':colors_2['text'],
    }
)

label_ia = html.Label(
    id='label_ia',
    children='Hola I',
    style={
        'color':colors_2['text'],
    }
)

label_ib = html.Label(
    id='label_ib',
    children='Hola I',
    style={
        'color':colors_2['text'],
    }
)


tab1 = html.Div(
    [
        dbc.Row(
            [
                dbc.Col(
                    label_va,
                    width=5,
                ),

                dbc.Col(
                    label_vb,
                    width=5,
                ),
            ],
            style={
                'backgroundColor':colors_2['cell'],
                'border-radius': '6px',
                'width':'95%',
                'text-align':'center',
                'margin-top':10,
            },
            
        ),


        dbc.Row(
            [
                dbc.Col(
                    label_ia,
                    width=5,
                ),

                dbc.Col(
                    label_ib,
                    width=5,
                ),
            ],
            style={
                'backgroundColor':colors_2['cell'],
                'border-radius': '6px',
                'width':'95%',
                'text-align':'center',
                'margin-top':10,
            },
            
        ),



        dbc.Row(
            [
                dbc.Col(
                    graph_pattern,
                    width=6,
                    style={
                        'backgroundColor':colors_2['cell'],
                        'border-radius': '6px',
                        'height':'20vh',
                        'margin-top':10,
                        'text-align':'center',
                    }
                ),

                dbc.Col(
                    graph_chart,
                    width=6,
                    style={
                        'backgroundColor':colors_2['cell'],
                        'border-radius': '6px',
                        'height':'20vh',
                        'margin-top':10,
                        'text-align':'center',
                    }
                ),
            ],
            style={
                'backgroundColor':colors_2['cell'],
                'border-radius': '6px',
                # 'margin-left':50,
                # 'margin-right':50,
                'width':'95%',
                'height':'100vh',
                'text-align':'center',
            },

        ),        

    ],
    style={
        'backgroundColor':colors_2['cell'],
        'border-radius': '6px',
        'text-align':'center',
        'margin-top':10,
        'margin-left':'auto',
        'margin-right':'auto',
        'width':'100%'
    }
    
)
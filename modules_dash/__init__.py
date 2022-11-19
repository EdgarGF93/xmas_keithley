from dash import dcc, html, Dash, dash_table, no_update, ctx
import dash_bootstrap_components as dbc
from dash_bootstrap_templates import load_figure_template
from dash.dependencies import Input, Output, State
import plotly.express as px
from .dash_header import header, tabs
from .styles import *
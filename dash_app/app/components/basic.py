from dash_app.app.utils.schemas import Filter
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd


def make_localisation_histo(
    df: pd.DataFrame
) -> go.Figure:
    
    fig = px.bar(
        df,
        x="localisation",
        title="Localisation",
        labels={
            "localisation": "Localisation",
            "count": "Number of samples"
        }
    )
    return fig

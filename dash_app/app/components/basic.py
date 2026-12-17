from dash_app.app.utils.schemas import Filter
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd


def make_samples_entity_histogram(
    df_orig: pd.DataFrame,
    filter_tissue_types: Filter,
    filter_entities: Filter,
    filter_columns: Filter,
) -> go.Figure:
    df = df_orig.loc[
        df_orig.tissue_type.isin(filter_tissue_types.selected)
        & (df_orig.entity.isin(filter_entities.selected))
    ]
    selected_column = filter_columns.selected[0]
    color_mapping = filter_columns.mappings
    df = df.sort_values(by="entity")

    if color_mapping is None:
        color_mapping = {}

    mapped_name = color_mapping.get(selected_column)

    fig = px.histogram(
        df,
        x="entity",
        color=mapped_name,
        labels={
            mapped_name: selected_column
        },
        category_orders={
            "entity": list(sorted(df["entity"].unique())),
            mapped_name: list(sorted(df[mapped_name].unique()))
        },
        title = "Samples per Entity"
    )
    fig.update_layout(
        yaxis_title="Samples [N]",
        xaxis = dict(
            title = "Entity",
            # tickmode = 'array',
            # tickvals = [0,1,2],
            # ticktext = list(sorted(df.entity.unique())),
        )
    )

    return fig

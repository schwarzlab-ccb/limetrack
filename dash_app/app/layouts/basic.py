import dash_bootstrap_components as dbc
from dash import dcc, html


layout = dbc.Row(
    [
            dbc.Container(
                [
                    dbc.Row(
                        dbc.Stack(
                            id="stack-cards-basic",
                            direction="horizontal",
                            gap=3,
                            class_name="d-flex p-0"
                        )
                    ),
                    dbc.Row(
                        dcc.Graph(id="localisation-graph"),
                        class_name="mt-3 border rounded p-2 shadow"
                    ),
                    dbc.Row(
                        dcc.Graph(id="localisation-graph1"),
                        class_name="mt-3 border rounded p-2 pb-4 shadow"
                    )
                ],
                fluid=True,
                id="container-dashboard",
                class_name="h-100 m-auto"
            ),
    ],
    id="main-row",
    class_name="h-100"
)
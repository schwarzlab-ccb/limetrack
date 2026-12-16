from dash_app.app.components.general import make_filterable_pie, make_card
from dash import Input, Output, State, no_update
from dash_app.app.utils.state_management import AppState
from dash_app.app.components.basic import (
    make_localisation_histo,
)


def register_callbacks(app):
    @app.callback(
        Output("stack-cards-basic", "children"),
        Input("app-state", "data"),
        Input("render-trigger", "data"),
        prevent_initial_call=True
    )
    def on_app_state_changed_cards(app_state: dict, _render_trigger: int):
        print("YO")
        state = AppState(app_state)
        df = state.get_dataset("basic")

        cards = [
            make_card(
                "Patients", df.patient_identifier.nunique()
            ),
            make_card(
                "Samples", df.shape[0]
            ),
            make_card(
               "Tissue Types", df.tissue_type.nunique()
            )
        ]

        return cards

    @app.callback(
        Output("localisation-graph", "figure"),
        Input("app-state", "data"),
        Input("render-trigger", "data"),
        prevent_initial_call=True
    )
    def on_app_state_changed_localisation_plot(app_state: dict, _render_trigger: int):
        print("lul")
        state = AppState(app_state)
        df = state.get_dataset("basic")

        return make_localisation_histo(df)

    @app.callback(
        Output("localisation-graph1", "figure"),
        Input("app-state", "data"),
        Input("render-trigger", "data"),
        prevent_initial_call=True
    )
    def on_app_state_changed_localisation_plot(app_state: dict, _render_trigger: int):
        print("lul")
        state = AppState(app_state)
        df = state.get_dataset("basic")

        return make_localisation_histo(df)

"""
Prototipo inicial de Dash para el Reto Global Classroom – Airbnb 2026.
No contiene datos reales ni modelos entrenados. Sustituir los placeholders
cuando el equipo cierre ciudad, variables y modelos.
"""
from dash import Dash, html, dcc

app = Dash(__name__, title="Airbnb Analytics | Global Classroom")
server = app.server

app.layout = html.Div(
    [
        html.H1("Airbnb Analytics – Global Classroom 2026"),
        html.P("Prototipo de interfaz. Los resultados se mostrarán cuando se integren datos y modelos validados."),
        html.Div(
            [
                html.Section([html.H3("Visualización 1"), html.P("Pendiente: análisis descriptivo relevante.")]),
                html.Section([html.H3("Visualización 2"), html.P("Pendiente: factores asociados al precio.")]),
                html.Section([html.H3("Visualización 3"), html.P("Pendiente: distribución geográfica o comparación seleccionada.")]),
            ],
            style={"display": "grid", "gridTemplateColumns": "repeat(3, 1fr)", "gap": "16px"},
        ),
        html.Hr(),
        html.H2("Estimación y recomendación"),
        html.P("Aquí se integrarán los modelos serializados y los controles de entrada definidos por el equipo."),
    ],
    style={"fontFamily": "Arial, sans-serif", "maxWidth": "1100px", "margin": "40px auto", "padding": "0 20px"},
)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8050, debug=False)

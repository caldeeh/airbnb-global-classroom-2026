"""
Tablero analítico – Reto Global Classroom Airbnb 2026 (Chicago)

Usuario: anfitrión independiente que quiere fijar un precio competitivo y saber
si su alojamiento tiene el perfil de los alojamientos que el mercado recomienda.

Modelos integrados (serializados en 03_modelos_predictivos/modelos_serializados):
- Regresión lineal múltiple – Modelo 3 del equipo TEC (precio por noche).
- Red neuronal Keras – Uniandes (recomendado / no recomendado).
"""
import json
import os
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from dash import Dash, Input, Output, State, dcc, html

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")
from tensorflow import keras  # noqa: E402

# ============================================================
# RUTAS Y CARGA DE ARTEFACTOS
# ============================================================
ROOT = Path(__file__).resolve().parents[1]
MODELOS = ROOT / "03_modelos_predictivos" / "modelos_serializados"
DATOS = ROOT / "data" / "processed" / "listings_clean.csv"
DEFINICION = ROOT / "03_modelos_predictivos" / "02_clasificacion" / "resultados" / "definicion_variable_objetivo.json"

modelo_precio = joblib.load(MODELOS / "regresion_tec_m3.joblib")
meta_precio = json.loads((MODELOS / "regresion_metadatos.json").read_text(encoding="utf-8"))
red_clasificacion = keras.models.load_model(MODELOS / "clasificacion_red_neuronal.keras")
prep_clasificacion = joblib.load(MODELOS / "clasificacion_preprocesador.joblib")
meta_clasif = json.loads((MODELOS / "clasificacion_metadatos.json").read_text(encoding="utf-8"))
definicion = json.loads(DEFINICION.read_text(encoding="utf-8"))
UMBRAL = float(meta_clasif["umbral_decision"])
_nombres = modelo_precio.named_steps["preprocessing"].get_feature_names_out()
_coef = pd.Series(modelo_precio.named_steps["model"].coef_, index=_nombres)
COEF_AMENIDADES = {c: float(_coef[f"numeric__{c}"]) for c in [
    "amenity_wifi", "amenity_kitchen", "amenity_air_conditioning", "amenity_heating", "amenity_washer",
    "amenity_dryer", "amenity_tv", "amenity_parking", "amenity_pool", "amenity_gym"]}
MAE = float(meta_precio["metricas_prueba"]["mae_usd"])

AMENIDADES = {
    "amenity_wifi": "Wifi",
    "amenity_kitchen": "Cocina",
    "amenity_air_conditioning": "Aire acondicionado",
    "amenity_heating": "Calefacción",
    "amenity_washer": "Lavadora",
    "amenity_dryer": "Secadora",
    "amenity_tv": "TV",
    "amenity_parking": "Parqueadero",
    "amenity_pool": "Piscina",
    "amenity_gym": "Gimnasio",
}
TIPOS_HABITACION = {
    "Entire home/apt": "Alojamiento entero",
    "Private room": "Habitación privada",
    "Hotel room": "Habitación de hotel",
    "Shared room": "Habitación compartida",
}

# ============================================================
# DATOS DEL MERCADO
# ============================================================
df = pd.read_csv(DATOS)
evaluable = (df["has_rating"] == 1) & (df["number_of_reviews"] >= definicion["min_resenas"])
df["categoria"] = np.where(
    evaluable,
    np.where(
        (df["review_scores_rating"] >= definicion["umbral_calificacion"])
        & (df["estimated_occupancy_l365d"] >= definicion["umbral_ocupacion_noches"]),
        "Recomendado",
        "No recomendado",
    ),
    "Sin evidencia suficiente",
)
df["tipo"] = df["room_type"].map(TIPOS_HABITACION)
df["precio"] = df["price_quote_price_per_night"]

centroides = df.groupby("neighbourhood_cleansed")[["latitude", "longitude"]].median()
BARRIOS = sorted(df["neighbourhood_cleansed"].unique())
tipos_propiedad_por_habitacion = (
    df.groupby("room_type")["property_type"].agg(lambda s: s.value_counts().index.tolist()).to_dict()
)
COLORES = {"Recomendado": "#1b7f5b", "No recomendado": "#c0504d", "Sin evidencia suficiente": "#b8b8b8"}


# ============================================================
# FUNCIONES DE PREDICCIÓN
# ============================================================
def entrada_precio(v: dict) -> pd.DataFrame:
    """Construye la fila de entrada del modelo TEC (mismos nombres y formatos que su entrenamiento)."""
    fila = dict(meta_precio["valores_por_defecto"])
    lat, lon = centroides.loc[v["barrio"]]
    fila.update({
        "accommodates": v["huespedes"], "bathrooms": v["banos"], "bedrooms": v["habitaciones"],
        "beds": v["camas"], "latitude": lat, "longitude": lon,
        "avg_minimum_nights": v["noches_minimas"], "has_availability": 1,
        "host_is_superhost": 0, "host_identity_verified": 1,
    })
    for col in AMENIDADES:
        fila[col] = int(col in v["amenidades"])
    fila["amenities_count"] = max(fila["amenities_count"], len(v["amenidades"]))
    # El TEC estandarizó barrio y tipo de habitación con .title()
    fila["neighbourhood_cleansed"] = v["barrio"].title()
    fila["room_type"] = v["tipo_habitacion"].title()
    fila["property_type"] = v["tipo_propiedad"]
    return pd.DataFrame([fila])[meta_precio["variables_numericas"] + meta_precio["variables_categoricas"]]


def entrada_clasificacion(v: dict, precios) -> pd.DataFrame:
    """Construye las entradas de la red (mismo proceso que preparar_caracteristicas del notebook)."""
    lat, lon = centroides.loc[v["barrio"]]
    precios = np.atleast_1d(precios).astype(float)
    return pd.DataFrame({
        "latitude": lat, "longitude": lon,
        "accommodates": float(v["huespedes"]), "bedrooms": float(v["habitaciones"]),
        "beds": float(v["camas"]), "bathrooms_quantity": float(v["banos"]),
        "bano_compartido": int(v["bano_compartido"]),
        "log_precio": np.log1p(precios),
        "availability_365": float(v["disponibilidad"]),
        "room_type": v["tipo_habitacion"], "property_type": v["tipo_propiedad"],
        "neighbourhood_cleansed": v["barrio"],
    })


def probabilidad(v: dict, precios) -> np.ndarray:
    X = prep_clasificacion.transform(entrada_clasificacion(v, precios)).astype("float32")
    return red_clasificacion.predict(X, verbose=0).ravel()


# ============================================================
# VISUALIZACIONES DEL MERCADO
# ============================================================
def filtrar(tipos):
    return df[df["room_type"].isin(tipos)] if tipos else df


def figura_mapa(datos):
    # scatter_geo se dibuja en SVG: no requiere WebGL, token ni descargar mosaicos de mapa
    fig = px.scatter_geo(
        datos, lat="latitude", lon="longitude", color="categoria", color_discrete_map=COLORES,
        hover_name="neighbourhood_cleansed",
        hover_data={"tipo": True, "precio": ":$.0f", "latitude": False, "longitude": False, "categoria": False},
        height=460, opacity=0.6, category_orders={"categoria": list(COLORES)[::-1]},  # recomendados encima
    )
    fig.update_traces(marker={"size": 4})
    fig.update_geos(fitbounds="locations", showland=True, landcolor="#eef1f4", showlakes=True,
                    lakecolor="#cfe3f2", showcountries=False, showcoastlines=False, bgcolor="rgba(0,0,0,0)",
                    resolution=50)
    fig.update_layout(margin=dict(l=0, r=0, t=0, b=0), legend=dict(title="", orientation="h", y=1.02, x=0))
    return fig


def figura_precio_barrio(datos):
    top = datos["neighbourhood_cleansed"].value_counts().head(15).index
    resumen = (
        datos[datos["neighbourhood_cleansed"].isin(top)]
        .groupby("neighbourhood_cleansed")["precio"].median().sort_values()
    )
    fig = px.bar(resumen, orientation="h", labels={"value": "Precio mediano por noche (USD)", "neighbourhood_cleansed": ""},
                 height=460, color_discrete_sequence=["#2f6f9f"])
    fig.update_layout(showlegend=False, margin=dict(l=0, r=10, t=10, b=0))
    fig.update_traces(hovertemplate="%{y}: $%{x:.0f}<extra></extra>")
    return fig


def figura_tasa_recomendacion(datos):
    evaluables = datos[datos["categoria"] != "Sin evidencia suficiente"].copy()
    evaluables["rango_precio"] = pd.qcut(
        evaluables["precio"], 5, labels=["Muy bajo", "Bajo", "Medio", "Alto", "Muy alto"]
    )
    tasa = (
        evaluables.groupby(["rango_precio", "tipo"], observed=True)["categoria"]
        .apply(lambda s: (s == "Recomendado").mean() * 100).reset_index(name="tasa")
    )
    rangos = evaluables.groupby("rango_precio", observed=True)["precio"].agg(["min", "max"])
    etiquetas = {r: f"{r}<br>${a:.0f}–{b:.0f}" for r, (a, b) in rangos.iterrows()}
    tasa["rango"] = tasa["rango_precio"].map(etiquetas)
    fig = px.bar(tasa, x="rango", y="tasa", color="tipo", barmode="group", height=380,
                 labels={"rango": "Rango de precio por noche", "tasa": "% recomendados", "tipo": ""},
                 color_discrete_sequence=px.colors.qualitative.Safe)
    fig.update_layout(margin=dict(l=0, r=0, t=10, b=0), legend=dict(orientation="h", y=1.1))
    return fig


def tarjeta(titulo, valor, detalle=""):
    return html.Div([html.Div(titulo, className="kpi-titulo"), html.Div(valor, className="kpi-valor"),
                     html.Div(detalle, className="kpi-detalle")], className="kpi")


# ============================================================
# DISEÑO
# ============================================================
app = Dash(__name__, title="Airbnb Chicago | Asistente para anfitriones")
server = app.server

opciones_tipo = [{"label": TIPOS_HABITACION[k], "value": k} for k in TIPOS_HABITACION]

pestana_mercado = html.Div([
    html.P("Explore el mercado de Airbnb en Chicago. Filtre por tipo de alojamiento para comparar precios y "
           "ver dónde están los alojamientos recomendados.", className="instruccion"),
    html.Div([
        html.Label("Tipo de alojamiento"),
        dcc.Dropdown(id="filtro-tipo", options=opciones_tipo, value=list(TIPOS_HABITACION), multi=True),
    ], className="filtro"),
    html.Div(id="kpis", className="kpis"),
    html.Div([
        html.Div([html.H3("1. ¿Dónde están los alojamientos recomendados?"), dcc.Graph(id="g-mapa")], className="panel"),
        html.Div([html.H3("2. Precio mediano por barrio (15 barrios con más oferta)"), dcc.Graph(id="g-barrios")], className="panel"),
    ], className="fila-2"),
    html.Div([html.H3("3. Tasa de recomendación según el rango de precio"),
              html.P("Muestra en qué rangos de precio es más frecuente que un alojamiento sea recomendado.", className="nota"),
              dcc.Graph(id="g-tasa")], className="panel"),
])

formulario = html.Div([
    html.H3("Datos de su alojamiento"),
    html.Label("Barrio"),
    dcc.Dropdown(id="in-barrio", options=BARRIOS, value="Near North Side", clearable=False),
    html.Label("Tipo de alojamiento"),
    dcc.Dropdown(id="in-tipo", options=opciones_tipo, value="Entire home/apt", clearable=False),
    html.Label("Tipo de propiedad"),
    dcc.Dropdown(id="in-propiedad", clearable=False),
    html.Div([
        html.Div([html.Label("Huéspedes"), dcc.Input(id="in-huespedes", type="number", min=1, max=16, value=4)]),
        html.Div([html.Label("Habitaciones"), dcc.Input(id="in-habitaciones", type="number", min=1, max=10, value=2)]),
        html.Div([html.Label("Camas"), dcc.Input(id="in-camas", type="number", min=1, max=16, value=2)]),
        html.Div([html.Label("Baños"), dcc.Input(id="in-banos", type="number", min=0.5, max=8, step=0.5, value=1)]),
    ], className="grid-4"),
    dcc.Checklist(id="in-compartido", options=[{"label": " El baño es compartido", "value": "si"}], value=[]),
    html.Label("Amenidades"),
    dcc.Checklist(id="in-amenidades", options=[{"label": f" {v}", "value": k} for k, v in AMENIDADES.items()],
                  value=["amenity_wifi", "amenity_kitchen", "amenity_air_conditioning", "amenity_heating",
                         "amenity_washer", "amenity_dryer", "amenity_tv"],
                  className="checklist-2"),
    html.Div([
        html.Div([html.Label("Noches mínimas"), dcc.Input(id="in-noches", type="number", min=1, max=365, value=2)]),
        html.Div([html.Label("Días disponibles al año"), dcc.Input(id="in-disponibilidad", type="number", min=0, max=365, value=250)]),
    ], className="grid-2"),
    html.Label("Precio por noche que piensa cobrar (USD) – opcional"),
    dcc.Input(id="in-precio", type="number", min=10, max=5000, placeholder="Si lo deja vacío se usa el precio estimado"),
    html.Button("Evaluar mi alojamiento", id="btn-evaluar", n_clicks=0, className="boton"),
], className="panel formulario")

pestana_asistente = html.Div([
    html.P("Ingrese las características de su alojamiento y pulse «Evaluar». El tablero estima un precio por noche "
           "competitivo (modelo de regresión) y la probabilidad de que su alojamiento tenga el perfil de los "
           "alojamientos recomendados (red neuronal).", className="instruccion"),
    html.Div([formulario, html.Div(id="resultados", className="resultados")], className="fila-asistente"),
])

app.layout = html.Div([
    html.Header([
        html.H1("Asistente para anfitriones de Airbnb – Chicago"),
        html.P("Reto Global Classroom 2026 · Universidad de los Andes y Tecnológico de Monterrey · "
               "Datos: Inside Airbnb, corte 19-sep-2026"),
    ]),
    dcc.Tabs([
        dcc.Tab(label="Mercado de Chicago", children=pestana_mercado),
        dcc.Tab(label="Evaluar mi alojamiento", children=pestana_asistente),
    ]),
    html.Footer(
        f"Precio: regresión lineal múltiple del equipo TEC (error medio ±USD {MAE:.0f}). "
        f"Recomendación: red neuronal Uniandes. «Recomendado» = ≥ {definicion['min_resenas']} reseñas, calificación ≥ "
        f"{definicion['umbral_calificacion']} y ocupación ≥ {definicion['umbral_ocupacion_noches']:.0f} noches/año."
    ),
], className="contenedor")


# ============================================================
# CALLBACKS
# ============================================================
@app.callback(
    Output("kpis", "children"), Output("g-mapa", "figure"), Output("g-barrios", "figure"), Output("g-tasa", "figure"),
    Input("filtro-tipo", "value"),
)
def actualizar_mercado(tipos):
    datos = filtrar(tipos)
    evaluables = datos[datos["categoria"] != "Sin evidencia suficiente"]
    kpis = [
        tarjeta("Alojamientos", f"{len(datos):,}".replace(",", ".")),
        tarjeta("Precio mediano por noche", f"${datos['precio'].median():.0f}"),
        tarjeta("Recomendados", f"{(evaluables['categoria'] == 'Recomendado').mean() * 100:.0f} %",
                "de los alojamientos con ≥ 5 reseñas"),
        tarjeta("Disponibilidad mediana", f"{datos['availability_365'].median():.0f} días/año"),
    ]
    return kpis, figura_mapa(datos), figura_precio_barrio(datos), figura_tasa_recomendacion(datos)


@app.callback(Output("in-propiedad", "options"), Output("in-propiedad", "value"), Input("in-tipo", "value"))
def actualizar_propiedades(tipo):
    opciones = tipos_propiedad_por_habitacion.get(tipo, [])
    return opciones, (opciones[0] if opciones else None)


@app.callback(
    Output("resultados", "children"),
    Input("btn-evaluar", "n_clicks"),
    State("in-barrio", "value"), State("in-tipo", "value"), State("in-propiedad", "value"),
    State("in-huespedes", "value"), State("in-habitaciones", "value"), State("in-camas", "value"),
    State("in-banos", "value"), State("in-compartido", "value"), State("in-amenidades", "value"),
    State("in-noches", "value"), State("in-disponibilidad", "value"), State("in-precio", "value"),
)
def evaluar(n, barrio, tipo, propiedad, huespedes, habitaciones, camas, banos, compartido, amenidades,
            noches, disponibilidad, precio_usuario):
    if not n:
        return html.Div("Complete el formulario y pulse «Evaluar mi alojamiento».", className="panel vacio")
    if None in (barrio, tipo, propiedad, huespedes, habitaciones, camas, banos, noches, disponibilidad):
        return html.Div("Por favor complete todos los campos numéricos.", className="panel alerta")

    v = dict(barrio=barrio, tipo_habitacion=tipo, tipo_propiedad=propiedad, huespedes=huespedes,
             habitaciones=habitaciones, camas=camas, banos=banos, bano_compartido="si" in (compartido or []),
             amenidades=amenidades or [], noches_minimas=noches, disponibilidad=disponibilidad)

    # 1. Precio estimado (modelo TEC)
    precio_est = float(np.clip(modelo_precio.predict(entrada_precio(v))[0], 20, meta_precio["precio_maximo_entrenamiento"]))
    precio_eval = float(precio_usuario) if precio_usuario else precio_est

    # 2. Probabilidad de recomendación (red neuronal)
    prob = float(probabilidad(v, precio_eval)[0])
    recomendado = prob >= UMBRAL

    # 3. Sensibilidad al precio y a la disponibilidad
    precios = np.linspace(max(20, precio_est * 0.5), precio_est * 1.6, 30)
    curva = probabilidad(v, precios)
    mejor_precio = float(precios[int(np.argmax(curva))])
    prob_disp = {d: float(probabilidad({**v, "disponibilidad": d}, precio_eval)[0]) for d in (90, 180, 270, 365)}

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=precios, y=curva * 100, mode="lines", line=dict(color="#2f6f9f", width=3),
                             hovertemplate="$%{x:.0f}: %{y:.0f} %<extra></extra>", name="Probabilidad"))
    fig.add_hline(y=UMBRAL * 100, line_dash="dot", line_color="#888", annotation_text="Umbral de recomendación")
    fig.add_vline(x=precio_est, line_dash="dash", line_color="#1b7f5b", annotation_text="Precio estimado")
    fig.add_trace(go.Scatter(x=[precio_eval], y=[prob * 100], mode="markers", marker=dict(size=12, color="#c0504d"),
                             name="Su precio", hovertemplate="$%{x:.0f}: %{y:.0f} %<extra></extra>"))
    fig.update_layout(height=300, margin=dict(l=0, r=0, t=10, b=0), showlegend=False,
                      xaxis_title="Precio por noche (USD)", yaxis_title="Probabilidad de ser recomendado (%)")

    # 4. Consejos basados en los modelos
    consejos = []
    if precio_usuario:
        diferencia = precio_eval - precio_est
        if diferencia > MAE:
            consejos.append(f"Su precio está ${diferencia:.0f} por encima del estimado para alojamientos similares. "
                            "Un precio más cercano al estimado lo hace más competitivo.")
        elif diferencia < -MAE:
            consejos.append(f"Su precio está ${-diferencia:.0f} por debajo del estimado: podría estar dejando de ganar dinero.")
        else:
            consejos.append("Su precio está dentro del rango estimado para alojamientos similares.")
    if abs(mejor_precio - precio_eval) > 0.1 * precio_eval:
        consejos.append(f"Según la red neuronal, la probabilidad de ser recomendado es más alta cerca de ${mejor_precio:.0f} por noche "
                        f"({curva.max() * 100:.0f} %).")
    mejor_disp = max(prob_disp, key=prob_disp.get)
    if mejor_disp != disponibilidad and prob_disp[mejor_disp] - prob > 0.05:
        consejos.append(f"Con {mejor_disp} días disponibles al año la probabilidad sube a {prob_disp[mejor_disp] * 100:.0f} %.")
    faltantes = [f"{AMENIDADES[a]} (+${c:.0f})" for a, c in COEF_AMENIDADES.items()
                 if c >= 5 and a not in (amenidades or [])]
    if faltantes:
        consejos.append("Según el modelo de precio, estas amenidades que no tiene se asocian con un precio por noche "
                        "mayor: " + ", ".join(faltantes) + ".")
    consejos.append("La recomendación depende sobre todo de la experiencia del huésped (calificación y ocupación): "
                    "el modelo solo indica si sus características se parecen a las de los alojamientos recomendados.")

    return html.Div([
        html.Div([
            tarjeta("Precio estimado por noche", f"${precio_est:.0f}",
                    f"Rango probable: ${max(precio_est - MAE, 0):.0f} – ${precio_est + MAE:.0f}"),
            tarjeta("Probabilidad de ser recomendado", f"{prob * 100:.0f} %",
                    f"con un precio de ${precio_eval:.0f}"),
            html.Div([html.Div("Resultado", className="kpi-titulo"),
                      html.Div("Recomendado" if recomendado else "No recomendado", className="kpi-valor"),
                      html.Div(f"umbral {UMBRAL * 100:.0f} %", className="kpi-detalle")],
                     className="kpi " + ("ok" if recomendado else "no")),
        ], className="kpis"),
        html.Div([html.H3("¿Cómo cambia la recomendación con el precio?"), dcc.Graph(figure=fig)], className="panel"),
        html.Div([html.H3("Consejos para su alojamiento"), html.Ul([html.Li(c) for c in consejos])], className="panel"),
    ])


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 8050)), debug=False)

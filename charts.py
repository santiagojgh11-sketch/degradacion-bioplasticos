"""Figuras interactivas del display board científico.

Todos los textos visibles de los gráficos están en español.
El eje Y de las series temporales es Peso (g), no pH.
"""

from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go

from data_loader import CONDICIONES, DIAS_ESPERADOS, MATERIALES

COLORES_PH = {
    "pH ácido": "#C0564A",
    "pH neutro": "#4A7BA0",
    "pH alcalino": "#2F8A78",
}

COLORES_MATERIAL = {
    "Papa": "#4E6F62",
    "Maíz": "#A67C3D",
    "Yuca": "#5E4E6E",
}

ESCALA_CALOR = [
    [0.00, "#F6F1E8"],
    [0.25, "#E3C7A0"],
    [0.50, "#D0895C"],
    [0.75, "#B85A45"],
    [1.00, "#6F2E2C"],
]

TITULOS_PESO = {
    "Papa": "Degradación del bioplástico de papa",
    "Maíz": "Degradación del bioplástico de maíz",
    "Yuca": "Degradación del bioplástico de yuca",
}

NOTAS_FIGURA = {
    1: (
        "Nota. El gráfico muestra la variación del peso del bioplástico de papa "
        "durante los 28 días de experimentación bajo condiciones de pH ácido, "
        "neutro y alcalino. La disminución del peso representa la pérdida de masa "
        "del material durante el proceso de degradación. La comparación de las "
        "tres líneas permite observar cómo las diferentes condiciones de pH "
        "influyen en la pérdida de masa del bioplástico y, por lo tanto, en su "
        "degradación."
    ),
    2: (
        "Nota. El gráfico muestra la variación del peso del bioplástico de maíz "
        "durante los 28 días de experimentación bajo condiciones de pH ácido, "
        "neutro y alcalino. La disminución del peso representa la pérdida de masa "
        "del material durante el proceso de degradación. La comparación entre las "
        "tres condiciones permite identificar diferencias en la pérdida de masa y "
        "evaluar el efecto de las condiciones de pH sobre la degradación del "
        "bioplástico de maíz."
    ),
    3: (
        "Nota. El gráfico muestra la variación del peso del bioplástico de yuca "
        "durante los 28 días de experimentación bajo condiciones de pH ácido, "
        "neutro y alcalino. La disminución del peso representa la pérdida de masa "
        "del material durante el proceso de degradación. La comparación de las "
        "tres condiciones permite observar el comportamiento del bioplástico "
        "frente a diferentes niveles de pH y determinar qué condición se "
        "relaciona con una mayor pérdida de masa."
    ),
    4: (
        "Nota. El gráfico compara el porcentaje de degradación de los bioplásticos "
        "elaborados a partir de papa, maíz y yuca al día 28 bajo condiciones de "
        "pH ácido, neutro y alcalino. Esta comparación permite identificar qué "
        "combinación de tipo de almidón y condición de pH presenta la mayor y la "
        "menor degradación al finalizar el período experimental."
    ),
    5: (
        "Nota. El gráfico circular compara la proporción correspondiente a los "
        "porcentajes de degradación de los bioplásticos de papa, maíz y yuca bajo "
        "condiciones de pH ácido al finalizar el período experimental. Esta "
        "comparación permite identificar cuál de los tres tipos de almidón "
        "presentó la mayor degradación en un mismo ambiente ácido."
    ),
    6: (
        "Nota. El mapa de calor presenta el porcentaje de degradación de los "
        "bioplásticos de papa, maíz y yuca bajo condiciones de pH ácido, neutro y "
        "alcalino al día 28. La intensidad de cada celda permite identificar "
        "visualmente las combinaciones de material y condición de pH asociadas "
        "con mayores o menores porcentajes de degradación, facilitando la "
        "comparación general de los resultados experimentales."
    ),
}

FIGURA_POR_MATERIAL = {"Papa": 1, "Maíz": 2, "Yuca": 3}

TIPOGRAFIA = "Segoe UI, Calibri, sans-serif"


def configuracion_plotly() -> dict:
    return {
        "displaylogo": False,
        "scrollZoom": True,
        "doubleClick": "reset",
        "displayModeBar": False,
        "responsive": True,
        "locale": "es",
    }


def _estilo_base(altura: int, mostrar_leyenda: bool = True) -> dict:
    return dict(
        font=dict(family=TIPOGRAFIA, size=13, color="#1C2B36"),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#FBFCFD",
        height=altura,
        margin=dict(l=58, r=18, t=28 if mostrar_leyenda else 16, b=52),
        hoverlabel=dict(
            bgcolor="#FFFFFF",
            bordercolor="#D5DCE3",
            font=dict(family=TIPOGRAFIA, size=13, color="#1C2B36"),
            align="left",
        ),
        separators=".,",
        modebar=dict(remove=["lasso2d", "select2d"]),
    )


def _ejes_comunes(fig: go.Figure) -> None:
    fig.update_xaxes(
        showgrid=False,
        linecolor="#C5CDD6",
        tickfont=dict(size=12, color="#3A4A57"),
        title_font=dict(size=13, color="#1C2B36"),
        zeroline=False,
    )
    fig.update_yaxes(
        showgrid=True,
        gridcolor="#E7ECF0",
        gridwidth=1,
        linecolor="#C5CDD6",
        tickfont=dict(size=12, color="#3A4A57"),
        title_font=dict(size=13, color="#1C2B36"),
        zeroline=False,
        rangemode="tozero",
    )


def figura_peso(pesos: pd.DataFrame, material: str, altura: int = 320) -> go.Figure:
    datos = pesos[pesos["Material"] == material]
    fig = go.Figure()

    for condicion in CONDICIONES:
        serie = datos[datos["Condicion"] == condicion].sort_values("Dia")
        fig.add_trace(
            go.Scatter(
                x=serie["Dia"],
                y=serie["Peso"],
                mode="lines+markers",
                name=condicion,
                line=dict(color=COLORES_PH[condicion], width=2.6),
                marker=dict(size=8, color=COLORES_PH[condicion], line=dict(width=0)),
                hovertemplate=(
                    "Día: %{x}<br>"
                    "Peso (g): %{y:.2f}<br>"
                    f"Condición de pH: {condicion}"
                    "<extra></extra>"
                ),
            )
        )

    fig.update_layout(
        **_estilo_base(altura),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.04,
            xanchor="center",
            x=0.5,
            title=dict(text=""),
            font=dict(size=12),
            bgcolor="rgba(0,0,0,0)",
        ),
        hovermode="closest",
        dragmode="zoom",
        xaxis=dict(
            title="Día",
            tickmode="array",
            tickvals=DIAS_ESPERADOS,
            ticktext=[str(d) for d in DIAS_ESPERADOS],
            dtick=7,
        ),
        yaxis=dict(title="Peso (g)", ticksuffix=""),
    )
    _ejes_comunes(fig)
    fig.update_xaxes(title_text="Día")
    fig.update_yaxes(title_text="Peso (g)")
    return fig


def figura_barras(degradacion: pd.DataFrame, altura: int = 320) -> go.Figure:
    fig = go.Figure()

    for condicion in CONDICIONES:
        serie = degradacion[degradacion["Condicion"] == condicion]
        serie = serie.set_index("Material").loc[MATERIALES]
        fig.add_trace(
            go.Bar(
                x=MATERIALES,
                y=serie["Porcentaje"],
                name=condicion,
                marker_color=COLORES_PH[condicion],
                marker_line_width=0,
                hovertemplate=(
                    "Material: %{x}<br>"
                    f"Condición de pH: {condicion}<br>"
                    "% de degradación: %{y:.2f} %"
                    "<extra></extra>"
                ),
            )
        )

    fig.update_layout(
        **_estilo_base(altura),
        barmode="group",
        bargap=0.28,
        bargroupgap=0.08,
        dragmode="zoom",
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.04,
            xanchor="center",
            x=0.5,
            title=dict(text=""),
            font=dict(size=12),
            bgcolor="rgba(0,0,0,0)",
        ),
        xaxis=dict(title="Tipo de almidón", categoryorder="array", categoryarray=MATERIALES),
        yaxis=dict(title="% de degradación", ticksuffix=""),
    )
    _ejes_comunes(fig)
    fig.update_xaxes(title_text="Tipo de almidón", showgrid=False)
    fig.update_yaxes(title_text="% de degradación")
    return fig


def figura_circular(degradacion: pd.DataFrame, altura: int = 320) -> go.Figure:
    acido = degradacion[degradacion["Condicion"] == "pH ácido"].set_index("Material")
    acido = acido.loc[MATERIALES]
    valores = acido["Porcentaje"].tolist()

    fig = go.Figure(
        data=[
            go.Pie(
                labels=MATERIALES,
                values=valores,
                customdata=valores,
                hole=0,
                sort=False,
                direction="clockwise",
                marker=dict(
                    colors=[COLORES_MATERIAL[m] for m in MATERIALES],
                    line=dict(color="#FFFFFF", width=2),
                ),
                texttemplate="%{label}<br>%{customdata:.2f} %",
                textinfo="text",
                textfont=dict(size=13, color="#FFFFFF", family=TIPOGRAFIA),
                hovertemplate=(
                    "Material: %{label}<br>"
                    "% de degradación: %{customdata:.2f} %"
                    "<extra></extra>"
                ),
                showlegend=False,
            )
        ]
    )
    layout = _estilo_base(altura, mostrar_leyenda=False)
    layout["margin"] = dict(l=16, r=16, t=16, b=16)
    fig.update_layout(
        **layout,
        uniformtext=dict(minsize=11, mode="hide"),
    )
    return fig


def figura_heatmap(degradacion: pd.DataFrame, altura: int = 320) -> go.Figure:
    tabla = degradacion.pivot(index="Material", columns="Condicion", values="Porcentaje")
    tabla = tabla.reindex(index=MATERIALES, columns=CONDICIONES)

    textos = [[f"{valor:.2f}" for valor in fila] for fila in tabla.values]

    fig = go.Figure(
        data=go.Heatmap(
            z=tabla.values,
            x=list(tabla.columns),
            y=list(tabla.index),
            colorscale=ESCALA_CALOR,
            text=textos,
            texttemplate="%{text}",
            textfont=dict(size=13, family=TIPOGRAFIA, color="#1C2B36"),
            colorbar=dict(
                title=dict(text="% de degradación", side="right", font=dict(size=12)),
                tickfont=dict(size=11),
                thickness=14,
                len=0.86,
                outlinewidth=0,
            ),
            hovertemplate=(
                "Material: %{y}<br>"
                "Condición de pH: %{x}<br>"
                "% de degradación: %{z:.2f} %"
                "<extra></extra>"
            ),
            xgap=3,
            ygap=3,
        )
    )
    layout = _estilo_base(altura, mostrar_leyenda=False)
    layout["margin"] = dict(l=70, r=70, t=18, b=58)
    fig.update_layout(
        **layout,
        xaxis=dict(title="Condición de pH", side="bottom", ticks=""),
        yaxis=dict(title="Tipo de almidón", autorange="reversed", ticks=""),
    )
    fig.update_xaxes(
        title_text="Condición de pH",
        showgrid=False,
        linecolor="#C5CDD6",
        tickfont=dict(size=12, color="#3A4A57"),
    )
    fig.update_yaxes(
        title_text="Tipo de almidón",
        showgrid=False,
        linecolor="#C5CDD6",
        tickfont=dict(size=12, color="#3A4A57"),
        autorange="reversed",
        rangemode="normal",
    )
    return fig

"""Display board científico interactivo de degradación de bioplásticos."""

from __future__ import annotations

import streamlit as st

from charts import (
    FIGURA_POR_MATERIAL,
    NOTAS_FIGURA,
    TITULOS_PESO,
    configuracion_plotly,
    figura_barras,
    figura_circular,
    figura_heatmap,
    figura_peso,
)
from data_loader import MATERIALES, find_excel_file, load_science_data, resultado_principal
from styles import CSS


def _inicializar_estado() -> None:
    if "vista" not in st.session_state:
        st.session_state.vista = "tablero"
    if "figura" not in st.session_state:
        st.session_state.figura = 1
    if "material_seleccionado" not in st.session_state:
        st.session_state.material_seleccionado = "Papa"


@st.cache_data(show_spinner=False)
def _cargar_datos():
    datos = load_science_data(find_excel_file())
    return datos.pesos, datos.degradacion, datos.avisos, datos.archivo


def _mostrar_grafico(fig, key: str) -> None:
    st.plotly_chart(
        fig,
        width="stretch",
        theme=None,
        config=configuracion_plotly(),
        key=key,
    )


def _abrir_figura(numero: int) -> None:
    st.session_state.vista = "figura"
    st.session_state.figura = numero


def _volver_tablero() -> None:
    st.session_state.vista = "tablero"


def _encabezado() -> None:
    st.markdown(
        """
        <div class="encabezado">
            <h1>DEGRADACIÓN DE BIOPLÁSTICOS</h1>
            <p>Evaluación de la degradación de bioplásticos elaborados a partir
            de almidón de papa, maíz y yuca bajo diferentes condiciones de pH.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _resultados_principales(degradacion) -> None:
    resumen = resultado_principal(degradacion)
    st.markdown('<div class="seccion-titulo">Resultados principales</div>', unsafe_allow_html=True)
    st.markdown(
        f"""
        <div class="resultados-grid">
            <div class="resultado-card destacada">
                <div class="resultado-label">Mayor degradación</div>
                <div class="resultado-valor">{resumen["porcentaje"]:.2f} %</div>
            </div>
            <div class="resultado-card">
                <div class="resultado-label">Material</div>
                <div class="resultado-valor">{resumen["material"]}</div>
            </div>
            <div class="resultado-card">
                <div class="resultado-label">Condición</div>
                <div class="resultado-valor">{resumen["condicion"]}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _cabecera_panel(figura: int, titulo: str) -> None:
    st.markdown(
        f"""
        <p class="panel-kicker">Figura {figura}</p>
        <p class="panel-titulo">{titulo}</p>
        """,
        unsafe_allow_html=True,
    )


def _tablero(pesos, degradacion) -> None:
    _encabezado()
    _resultados_principales(degradacion)

    izquierda, derecha = st.columns(2, gap="medium")

    with izquierda:
        with st.container(border=True):
            material = st.segmented_control(
                "Tipo de almidón",
                options=MATERIALES,
                default=st.session_state.material_seleccionado,
                key="selector_almidon",
                width="stretch",
            )
            if material is None:
                material = st.session_state.material_seleccionado
            else:
                st.session_state.material_seleccionado = material
            numero = FIGURA_POR_MATERIAL[material]
            titulo = TITULOS_PESO[material]
            _cabecera_panel(numero, titulo)
            _mostrar_grafico(figura_peso(pesos, material, altura=305), key="tablero_peso")
            if st.button("Abrir gráfico", key="abrir_peso", width="stretch"):
                _abrir_figura(numero)
                st.rerun()

        with st.container(border=True):
            _cabecera_panel(5, "Porcentaje de degradación en pH ácido")
            _mostrar_grafico(figura_circular(degradacion, altura=305), key="tablero_circular")
            if st.button("Abrir gráfico", key="abrir_circular", width="stretch"):
                _abrir_figura(5)
                st.rerun()

    with derecha:
        with st.container(border=True):
            _cabecera_panel(4, "Comparación del % de degradación (día 28)")
            _mostrar_grafico(figura_barras(degradacion, altura=305), key="tablero_barras")
            if st.button("Abrir gráfico", key="abrir_barras", width="stretch"):
                _abrir_figura(4)
                st.rerun()

        with st.container(border=True):
            _cabecera_panel(6, "Comparación de la degradación según el tipo de almidón y pH")
            _mostrar_grafico(figura_heatmap(degradacion, altura=305), key="tablero_heatmap")
            if st.button("Abrir gráfico", key="abrir_heatmap", width="stretch"):
                _abrir_figura(6)
                st.rerun()


def _titulo_figura(numero: int) -> str:
    if numero in FIGURA_POR_MATERIAL.values():
        material = next(m for m, n in FIGURA_POR_MATERIAL.items() if n == numero)
        return TITULOS_PESO[material]
    if numero == 4:
        return "Comparación del % de degradación (día 28)"
    if numero == 5:
        return "Porcentaje de degradación en pH ácido"
    return "Comparación de la degradación según el tipo de almidón y pH"


def _grafico_figura(numero: int, pesos, degradacion):
    if numero == 1:
        return figura_peso(pesos, "Papa", altura=560)
    if numero == 2:
        return figura_peso(pesos, "Maíz", altura=560)
    if numero == 3:
        return figura_peso(pesos, "Yuca", altura=560)
    if numero == 4:
        return figura_barras(degradacion, altura=560)
    if numero == 5:
        return figura_circular(degradacion, altura=560)
    return figura_heatmap(degradacion, altura=560)


def _vista_ampliada(pesos, degradacion) -> None:
    numero = int(st.session_state.figura)
    titulo = _titulo_figura(numero)
    nota = NOTAS_FIGURA[numero]

    _encabezado()

    acciones = st.columns([2.2, 1.6, 6.2])
    with acciones[0]:
        if st.button("Volver al tablero científico", type="primary", key="volver"):
            _volver_tablero()
            st.rerun()
    with acciones[1]:
        if st.button("Restablecer vista", key="restablecer"):
            st.session_state["revision_grafico"] = st.session_state.get("revision_grafico", 0) + 1

    revision = st.session_state.get("revision_grafico", 0)

    st.markdown('<div class="vista-ampliada">', unsafe_allow_html=True)
    st.markdown(
        f"""
        <p class="figura-num">Figura {numero}</p>
        <p class="figura-titulo">{titulo}</p>
        """,
        unsafe_allow_html=True,
    )
    _mostrar_grafico(
        _grafico_figura(numero, pesos, degradacion),
        key=f"ampliada_{numero}_{revision}",
    )
    st.markdown("</div>", unsafe_allow_html=True)

    texto_nota = nota
    if texto_nota.startswith("Nota. "):
        resto = texto_nota[6:]
        st.markdown(
            f'<div class="nota-figura"><strong>Nota.</strong> {resto}</div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(f'<div class="nota-figura">{texto_nota}</div>', unsafe_allow_html=True)


def main() -> None:
    st.set_page_config(
        page_title="Degradación de bioplásticos",
        page_icon="🧪",
        layout="wide",
        initial_sidebar_state="collapsed",
        menu_items={"Get Help": None, "Report a bug": None, "About": None},
    )
    st.markdown(CSS, unsafe_allow_html=True)
    _inicializar_estado()

    pesos, degradacion, _avisos, _archivo = _cargar_datos()

    if st.session_state.vista == "figura":
        _vista_ampliada(pesos, degradacion)
    else:
        _tablero(pesos, degradacion)


if __name__ == "__main__":
    main()

"""Estilos visuales del display board científico."""

CSS = """
<style>
    @import url("https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;500;600;700&display=swap");

    html, body, [class*="css"] {
        font-family: "Source Sans 3", "Segoe UI", Calibri, sans-serif;
    }

    .stApp {
        background: #E8EDF1;
    }

    .block-container {
        padding-top: 0.85rem;
        padding-bottom: 0.9rem;
        padding-left: 1.4rem;
        padding-right: 1.4rem;
        max-width: 1480px;
    }

    header[data-testid="stHeader"] { display: none; }
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
    .stAppDeployButton { display: none; }
    div[data-testid="stToolbar"] { display: none; }
    div[data-testid="stDecoration"] { display: none; }
    [data-testid="stStatusWidget"] { display: none; }
    [data-testid="stSidebar"] { display: none; }

    .encabezado {
        background: #FFFFFF;
        border: 1px solid #DDE3EA;
        border-radius: 18px;
        box-shadow: 0 1px 2px rgba(16, 24, 40, 0.04), 0 6px 16px rgba(16, 24, 40, 0.04);
        padding: 0.85rem 1.25rem 0.9rem;
        margin-bottom: 0.75rem;
        border-top: 4px solid #3D6B7A;
    }

    .encabezado h1 {
        margin: 0;
        font-size: 1.72rem;
        letter-spacing: 0.06em;
        font-weight: 700;
        color: #1C2B36;
        line-height: 1.15;
    }

    .encabezado p {
        margin: 0.28rem 0 0;
        color: #5A6A78;
        font-size: 0.96rem;
        line-height: 1.35;
    }

    .seccion-titulo {
        margin: 0.15rem 0 0.55rem;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.12em;
        color: #5A6A78;
        text-transform: uppercase;
    }

    .resultados-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 0.75rem;
        margin-bottom: 0.85rem;
    }

    .resultado-card {
        background: #FFFFFF;
        border: 1px solid #DDE3EA;
        border-radius: 16px;
        box-shadow: 0 1px 2px rgba(16, 24, 40, 0.04), 0 6px 16px rgba(16, 24, 40, 0.04);
        padding: 0.75rem 1rem 0.85rem;
        min-height: 86px;
    }

    .resultado-label {
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.11em;
        text-transform: uppercase;
        color: #6A7A88;
        margin-bottom: 0.25rem;
    }

    .resultado-valor {
        font-size: 1.55rem;
        font-weight: 700;
        color: #1C2B36;
        line-height: 1.2;
    }

    .resultado-card.destacada .resultado-valor {
        color: #C0564A;
    }

    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: #FFFFFF;
        border: 1px solid #DDE3EA !important;
        border-radius: 18px !important;
        box-shadow: 0 1px 2px rgba(16, 24, 40, 0.04), 0 6px 16px rgba(16, 24, 40, 0.04);
        padding: 0.15rem 0.15rem 0.35rem;
    }

    .panel-kicker {
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        color: #3D6B7A;
        margin: 0;
    }

    .panel-titulo {
        font-size: 1.02rem;
        font-weight: 600;
        color: #1C2B36;
        margin: 0.1rem 0 0.15rem;
        line-height: 1.25;
    }

    .figura-num {
        font-size: 0.95rem;
        font-weight: 700;
        color: #1C2B36;
        margin: 0.35rem 0 0;
    }

    .figura-titulo {
        font-size: 1.18rem;
        font-weight: 600;
        font-style: italic;
        color: #1C2B36;
        margin: 0.15rem 0 0.65rem;
    }

    .nota-figura {
        margin-top: 0.7rem;
        font-size: 0.92rem;
        line-height: 1.45;
        color: #3A4A57;
        background: #FFFFFF;
        border: 1px solid #DDE3EA;
        border-radius: 16px;
        box-shadow: 0 1px 2px rgba(16, 24, 40, 0.04);
        padding: 0.9rem 1.1rem;
    }

    .nota-figura strong {
        font-style: italic;
        font-weight: 700;
    }

    .vista-ampliada {
        background: #FFFFFF;
        border: 1px solid #DDE3EA;
        border-radius: 18px;
        box-shadow: 0 1px 2px rgba(16, 24, 40, 0.04), 0 6px 16px rgba(16, 24, 40, 0.04);
        padding: 0.9rem 1.15rem 1rem;
    }

    div[data-testid="stSlider"] label,
    div[data-testid="stSelectSlider"] label,
    div[data-testid="stSegmentedControl"] label {
        font-size: 0.82rem !important;
        font-weight: 600 !important;
        color: #3A4A57 !important;
    }

    div[data-testid="stSegmentedControl"] > div {
        background: #F3F6F8;
        border-radius: 999px;
        padding: 0.2rem;
        border: 1px solid #DDE3EA;
    }

    div[data-testid="stSegmentedControl"] button {
        border-radius: 999px !important;
        font-weight: 600 !important;
    }

    div[data-testid="stSelectSlider"] div[role="slider"],
    div[data-testid="stSlider"] div[role="slider"] {
        border-radius: 999px !important;
    }

    .stButton > button {
        border-radius: 999px;
        border: 1px solid #D0D7DE;
        background: #F7F9FB;
        color: #1C2B36;
        font-weight: 600;
        letter-spacing: 0.01em;
        box-shadow: none;
        padding: 0.3rem 0.95rem;
    }

    .stButton > button:hover {
        border-color: #3D6B7A;
        color: #3D6B7A;
        background: #FFFFFF;
    }

    .stButton > button[kind="primary"] {
        background: #3D6B7A;
        color: #FFFFFF;
        border-color: #3D6B7A;
    }

    iframe[title="streamlit_plotly"] {
        border-radius: 12px;
    }

    [data-testid="stPlotlyChart"] {
        border-radius: 12px;
    }
</style>
"""

"""Carga y validación de los datos experimentales desde el archivo Excel.

El archivo Excel es la fuente oficial. Este módulo no modifica ni sobrescribe
el archivo; solo lo lee.

Interpretación confirmada de la estructura:

- Los bloques Corn / Potato / Yucca corresponden a Maíz / Papa / Yuca.
- Las columnas «Acid pH», «Neutral pH» y «Alkaline pH» son condiciones
  experimentales. Los valores numéricos de esas columnas son PESO EN GRAMOS.
- La columna «% Degradation» contiene los porcentajes oficiales, almacenados
  como proporción (0.4283 = 42.83 %).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import pandas as pd

DIAS_ESPERADOS = [0, 7, 14, 21, 28]

MATERIAL_EXCEL_A_ES = {
    "Corn": "Maíz",
    "Potato": "Papa",
    "Yucca": "Yuca",
}

MATERIALES = ["Papa", "Maíz", "Yuca"]

CONDICION_EXCEL_A_ES = {
    "Acid pH": "pH ácido",
    "Neutral pH": "pH neutro",
    "Alkaline pH": "pH alcalino",
    "Acid": "pH ácido",
    "Neutral": "pH neutro",
    "Alkaline": "pH alcalino",
}

CONDICIONES = ["pH ácido", "pH neutro", "pH alcalino"]

COLUMNAS_PESO = {
    "pH ácido": 1,
    "pH neutro": 2,
    "pH alcalino": 3,
}

ENCABEZADOS_PESO_ESPERADOS = ["Acid pH", "Neutral pH", "Alkaline pH"]


@dataclass
class DatosExperimento:
    pesos: pd.DataFrame
    degradacion: pd.DataFrame
    avisos: list[str] = field(default_factory=list)
    archivo: str = ""


def find_excel_file(project_dir: Path | None = None) -> Path:
    """Localiza el archivo Excel Science Results en la carpeta del proyecto."""
    if project_dir is None:
        project_dir = Path(__file__).resolve().parent

    coincidencias = sorted(project_dir.glob("Science Results*.xlsx"))
    if not coincidencias:
        raise FileNotFoundError(
            f"No se encontró un archivo Excel «Science Results*.xlsx» en {project_dir}."
        )
    return coincidencias[0]


def _es_dia(valor) -> bool:
    if pd.isna(valor):
        return False
    if isinstance(valor, (int, float)):
        return float(valor).is_integer()
    return str(valor).strip().isdigit()


def _traducir_material(etiqueta: str) -> str:
    limpio = etiqueta.strip()
    if limpio not in MATERIAL_EXCEL_A_ES:
        raise ValueError(f"Material no reconocido en el Excel: {etiqueta!r}")
    return MATERIAL_EXCEL_A_ES[limpio]


def _traducir_condicion(etiqueta: str) -> str:
    limpio = etiqueta.strip()
    if limpio not in CONDICION_EXCEL_A_ES:
        raise ValueError(f"Condición de pH no reconocida en el Excel: {etiqueta!r}")
    return CONDICION_EXCEL_A_ES[limpio]


def _porcentaje_oficial(valor: float) -> float:
    """Convierte la proporción del Excel (0.4283) al porcentaje oficial (42.83)."""
    numero = float(valor)
    if numero <= 1:
        return round(numero * 100, 2)
    return round(numero, 2)


def _validar(pesos: pd.DataFrame, degradacion: pd.DataFrame) -> list[str]:
    avisos: list[str] = []

    if pesos["Dia"].dtype.kind not in "iu":
        if not pd.api.types.is_numeric_dtype(pesos["Dia"]):
            avisos.append("Los días no son numéricos.")
    if not pd.api.types.is_numeric_dtype(pesos["Peso"]):
        avisos.append("Los pesos no son numéricos.")
    if not pd.api.types.is_numeric_dtype(degradacion["Porcentaje"]):
        avisos.append("Los porcentajes de degradación no son numéricos.")

    materiales_encontrados = list(pesos["Material"].unique())
    if set(materiales_encontrados) != set(MATERIALES):
        avisos.append(
            "Los materiales leídos no coinciden con Papa, Maíz y Yuca: "
            f"{materiales_encontrados}."
        )

    for material in MATERIALES:
        subset = pesos[pesos["Material"] == material]
        condiciones = list(subset["Condicion"].unique())
        if set(condiciones) != set(CONDICIONES):
            avisos.append(
                f"{material} no tiene las tres condiciones de pH. "
                f"Encontradas: {condiciones}."
            )
        dias = sorted(int(d) for d in subset["Dia"].unique())
        if dias != DIAS_ESPERADOS:
            avisos.append(
                f"{material} no tiene los días esperados {DIAS_ESPERADOS}. "
                f"Encontrados: {dias}."
            )
        for condicion in CONDICIONES:
            n = len(subset[subset["Condicion"] == condicion])
            if n != len(DIAS_ESPERADOS):
                avisos.append(
                    f"{material} / {condicion}: se esperaban "
                    f"{len(DIAS_ESPERADOS)} mediciones de peso y hay {n}."
                )

    combinaciones = degradacion[["Material", "Condicion"]].drop_duplicates()
    if len(combinaciones) != 9:
        avisos.append(
            "No hay exactamente 9 porcentajes oficiales "
            "(3 materiales × 3 condiciones)."
        )

    for material in MATERIALES:
        for condicion in CONDICIONES:
            serie_peso = pesos[
                (pesos["Material"] == material) & (pesos["Condicion"] == condicion)
            ].sort_values("Dia")
            oficial = degradacion[
                (degradacion["Material"] == material)
                & (degradacion["Condicion"] == condicion)
            ]
            if serie_peso.empty or oficial.empty:
                continue
            peso_inicial = float(serie_peso.iloc[0]["Peso"])
            peso_final = float(serie_peso.iloc[-1]["Peso"])
            if peso_inicial == 0:
                avisos.append(
                    f"{material} / {condicion}: el peso inicial es 0 g; "
                    "no es posible verificar el porcentaje por pérdida de peso."
                )
                continue
            calculado = round(((peso_inicial - peso_final) / peso_inicial) * 100, 2)
            oficial_valor = float(oficial.iloc[0]["Porcentaje"])
            if abs(calculado - oficial_valor) > 0.05:
                avisos.append(
                    f"{material} / {condicion}: el % oficial del Excel es "
                    f"{oficial_valor:.2f} %, pero ((peso dia 0 - peso dia 28) / "
                    f"peso dia 0) x 100 = {calculado:.2f} % "
                    f"(pesos: {peso_inicial:g} g -> {peso_final:g} g). "
                    "Se conserva el valor oficial del Excel."
                )

    return avisos


def load_science_data(excel_path: Path | None = None) -> DatosExperimento:
    """Lee el Excel y devuelve tablas ordenadas de peso y degradación oficial."""
    if excel_path is None:
        excel_path = find_excel_file()

    crudo = pd.read_excel(excel_path, header=None, engine="openpyxl")

    filas_peso: list[dict] = []
    filas_degradacion: list[dict] = []
    avisos: list[str] = []
    material_actual: str | None = None

    for _, fila in crudo.iterrows():
        primera = fila.iloc[0]

        if pd.notna(primera) and str(primera).strip() == "Day":
            encabezados = [str(fila.iloc[i]).strip() for i in range(1, 4)]
            if encabezados != ENCABEZADOS_PESO_ESPERADOS:
                avisos.append(
                    "Encabezados de peso distintos a los esperados "
                    f"(Acid pH / Neutral pH / Alkaline pH): {encabezados}."
                )
            continue

        if pd.notna(primera) and not _es_dia(primera):
            material_actual = _traducir_material(str(primera))
            continue

        if material_actual is None:
            continue

        if _es_dia(primera):
            dia = int(float(primera))
            for condicion, indice in COLUMNAS_PESO.items():
                valor = fila.iloc[indice]
                if pd.isna(valor):
                    avisos.append(
                        f"Falta el peso de {material_actual} / {condicion} "
                        f"en el día {dia}."
                    )
                    continue
                filas_peso.append(
                    {
                        "Material": material_actual,
                        "Dia": dia,
                        "Condicion": condicion,
                        "Peso": float(valor),
                    }
                )

        if pd.notna(fila.iloc[5]) and pd.notna(fila.iloc[6]):
            condicion = _traducir_condicion(str(fila.iloc[5]))
            filas_degradacion.append(
                {
                    "Material": material_actual,
                    "Condicion": condicion,
                    "Porcentaje": _porcentaje_oficial(fila.iloc[6]),
                }
            )

    pesos = pd.DataFrame(filas_peso)
    degradacion = pd.DataFrame(filas_degradacion)

    if pesos.empty or degradacion.empty:
        raise ValueError("No fue posible leer los datos experimentales del Excel.")

    pesos["Material"] = pd.Categorical(pesos["Material"], categories=MATERIALES, ordered=True)
    pesos["Condicion"] = pd.Categorical(
        pesos["Condicion"], categories=CONDICIONES, ordered=True
    )
    degradacion["Material"] = pd.Categorical(
        degradacion["Material"], categories=MATERIALES, ordered=True
    )
    degradacion["Condicion"] = pd.Categorical(
        degradacion["Condicion"], categories=CONDICIONES, ordered=True
    )

    pesos = pesos.sort_values(["Material", "Condicion", "Dia"]).reset_index(drop=True)
    degradacion = degradacion.sort_values(["Material", "Condicion"]).reset_index(drop=True)

    avisos.extend(_validar(pesos, degradacion))

    return DatosExperimento(
        pesos=pesos,
        degradacion=degradacion,
        avisos=avisos,
        archivo=excel_path.name,
    )


def resultado_principal(degradacion: pd.DataFrame) -> dict:
    """Identifica la mayor degradación oficial y su material/condición."""
    fila = degradacion.loc[degradacion["Porcentaje"].idxmax()]
    return {
        "porcentaje": float(fila["Porcentaje"]),
        "material": str(fila["Material"]),
        "condicion": str(fila["Condicion"]),
    }

# ---------------------------------------------------------------------------
# Autor:      Mario Pareja Nieto
# Data:       Maig 2026
# Centre:     IOC - CE IABD (Intel·ligència Artificial i Big Data)
# Mòdul:      5073 - Programació en Intel·ligència Artificial
# Unitat:     U5 - Gestió de projectes d'intel·ligència artificial
# ---------------------------------------------------------------------------
"""
Exercici 5 - Classificació global 1995-2025.

Funcions:
    - add_points: Afegeix columnes de punts per partit al dataset.
    - fun_total_points: Calcula el total de punts per equip.
    - guanyador_historic: Retorna l'equip amb més punts acumulats.
"""

import pandas as pd  # Manipulació de dades amb DataFrames


def add_points(data: pd.DataFrame) -> pd.DataFrame:
    """
    Afegeix les columnes 'points_home' i 'points_away' al dataset,
    amb els punts aconseguits per cada equip en cada partit (3, 1 o 0).

    Args:
        data (pd.DataFrame): DataFrame amb la columna 'FTR'.

    Returns:
        pd.DataFrame: DataFrame amb les noves columnes de punts.

    Raises:
        ValueError: Si falta la columna 'FTR'.
    """

    # Validació de columna obligatòria
    if "FTR" not in data.columns:
        raise ValueError("El DataFrame no conté la columna 'FTR'.")

    # Copia del DataFrame per evitar modificacions sobre l'original
    data = data.copy()

    # Assignació de punts segons resultat del partit:
    # H = victòria local, A = victòria visitant, D = empat
    data["points_home"] = data["FTR"].map({"H": 3, "D": 1, "A": 0})
    data["points_away"] = data["FTR"].map({"A": 3, "D": 1, "H": 0})

    return data


def fun_total_points(data: pd.DataFrame) -> tuple[pd.Series, pd.DataFrame]:
    """
    Calcula el total de punts acumulats per cada equip des de 1995.

    Args:
        data (pd.DataFrame): DataFrame amb 'HomeTeam', 'AwayTeam',
                             'points_home' i 'points_away'.

    Returns:
        tuple[pd.Series, pd.DataFrame]:
            - Series amb punts totals per equip
            - DataFrame equivalent ordenat

    Raises:
        ValueError: Si falten columnes necessàries.
    """

    # Columnes imprescindibles per al càlcul
    required = {"HomeTeam", "AwayTeam", "points_home", "points_away"}

    # Validació d'estructura del DataFrame
    if not required.issubset(data.columns):
        missing = required - set(data.columns)
        raise ValueError(f"Falten columnes al DataFrame: {missing}")

    # Punts aconseguits com a local
    home_pts = data.groupby("HomeTeam")["points_home"].sum()

    # Punts aconseguits com a visitant
    away_pts = data.groupby("AwayTeam")["points_away"].sum()

    # Suma total de punts per equip
    total_points = (
        home_pts.add(away_pts, fill_value=0)
        .astype(int)
        .sort_values(ascending=False)
    )

    # Assignació de noms per claredat
    total_points.index.name = "Team"
    total_points.name = "points"

    # Conversió a DataFrame per anàlisi posterior
    df_total_points = total_points.reset_index()

    return total_points, df_total_points


def guanyador_historic(df_total_points: pd.DataFrame) -> str:
    """
    Retorna el nom de l'equip amb més punts acumulats històricament.

    Args:
        df_total_points (pd.DataFrame): DataFrame amb 'Team' i 'points'.

    Returns:
        str: Equip amb més punts totals.

    Raises:
        ValueError: Si falten columnes necessàries.
    """

    # Validació de columnes requerides
    required = {"Team", "points"}
    if not required.issubset(df_total_points.columns):
        missing = required - set(df_total_points.columns)
        raise ValueError(f"Falten columnes al DataFrame: {missing}")

    # Índex del màxim de punts
    idx = df_total_points["points"].idxmax()

    # Retorn del nom de l'equip guanyador històric
    return df_total_points.loc[idx, "Team"]

# ---------------------------------------------------------------------------
# Autor:      Mario Pareja Nieto
# Data:       Maig 2026
# Centre:     IOC - CE IABD (Intel·ligència Artificial i Big Data)
# Mòdul:      5073 - Programació en Intel·ligència Artificial
# Unitat:     U5 - Gestió de projectes d'intel·ligència artificial
# ---------------------------------------------------------------------------
"""
Exercici 6 - Dataframe resum_1995_2025 i capacitat dels estadis.

Funcions:
    - fun_total_goals: Calcula el total de gols locals, visitants i totals.
    - fun_total_goals_by_team: Calcula els gols per equip.
    - fun_resum_1996_2025: Crea el dataframe resum combinat.
    - add_stadium_capacity: Afegeix la capacitat dels estadis al resum.
"""

import pandas as pd  # Manipulació de dades amb DataFrames


def fun_total_goals(data: pd.DataFrame) -> tuple[int, int, int]:
    """
    Calcula el total de gols marcats pels equips locals, visitants i el total.

    Args:
        data (pd.DataFrame): DataFrame amb les columnes 'FTHG' i 'FTAG'.

    Returns:
        tuple[int, int, int]: (gols locals, gols visitants, total gols)

    Raises:
        ValueError: Si falten columnes obligatòries.
    """

    # Columnes necessàries per al càlcul
    required = {"FTHG", "FTAG"}

    # Validació d’estructura del DataFrame
    if not required.issubset(data.columns):
        missing = required - set(data.columns)
        raise ValueError(f"Falten columnes al DataFrame: {missing}")

    # Suma de gols dels equips locals
    home_goals: int = int(data["FTHG"].sum())

    # Suma de gols dels equips visitants
    away_goals: int = int(data["FTAG"].sum())

    # Total global de gols
    total_goals: int = home_goals + away_goals

    return home_goals, away_goals, total_goals


def fun_total_goals_by_team(
    data: pd.DataFrame
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Calcula els gols marcats per cada equip com a local, visitant i total.

    Args:
        data (pd.DataFrame): DataFrame amb equips i gols.

    Returns:
        tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
            - gols locals per equip
            - gols visitants per equip
            - gols totals per equip

    Raises:
        ValueError: Si falten columnes necessàries.
    """

    # Columnes imprescindibles per al càlcul
    required = {"HomeTeam", "AwayTeam", "FTHG", "FTAG"}

    # Validació del DataFrame
    if not required.issubset(data.columns):
        missing = required - set(data.columns)
        raise ValueError(f"Falten columnes al DataFrame: {missing}")

    # Gols marcats com a local per equip
    home_goals_by_team = (
        data.groupby("HomeTeam")["FTHG"].sum()
        .rename("home_goals")
        .rename_axis("Team")
        .reset_index()
    )

    # Gols marcats com a visitant per equip
    away_goals_by_team = (
        data.groupby("AwayTeam")["FTAG"].sum()
        .rename("away_goals")
        .rename_axis("Team")
        .reset_index()
    )

    # Càlcul de gols totals combinant locals + visitants
    total_goals_by_team = (
        home_goals_by_team.set_index("Team")["home_goals"]
        .add(
            away_goals_by_team.set_index("Team")["away_goals"],
            fill_value=0
        )
        .astype(int)
        .rename("total_goals")
        .reset_index()
    )

    return home_goals_by_team, away_goals_by_team, total_goals_by_team


def fun_resum_1996_2025(
    total_points_by_team: pd.DataFrame,
    home_goals_by_team: pd.DataFrame,
    away_goals_by_team: pd.DataFrame,
    total_goals_by_team: pd.DataFrame
) -> pd.DataFrame:
    """
    Crea el dataframe resum combinant punts i estadístiques de gols.

    Args:
        total_points_by_team (pd.DataFrame): Punts totals per equip.
        home_goals_by_team (pd.DataFrame): Gols locals.
        away_goals_by_team (pd.DataFrame): Gols visitants.
        total_goals_by_team (pd.DataFrame): Gols totals.

    Returns:
        pd.DataFrame: DataFrame resum amb totes les mètriques per equip.
    """

    # Conversió de tots els DataFrames a índex per facilitar concatenació
    dfs = [
        df.set_index("Team") for df in [
            total_points_by_team,
            home_goals_by_team,
            away_goals_by_team,
            total_goals_by_team
        ]
    ]

    # Concatenació horitzontal de totes les mètriques
    resum = pd.concat(dfs, axis=1).reset_index()

    # Ordenació per punts (importància competitiva)
    resum = resum.sort_values("points", ascending=False).reset_index(drop=True)

    return resum


def add_stadium_capacity(
    resum_1996_2025: pd.DataFrame,
    stadium_capacity: dict
) -> pd.DataFrame:
    """
    Afegeix la capacitat dels estadis al dataframe resum.

    Args:
        resum_1996_2025 (pd.DataFrame): DataFrame amb columna 'Team'.
        stadium_capacity (dict): Diccionari equip → capacitat estadi.

    Returns:
        pd.DataFrame: DataFrame amb nova columna 'stadium_capacity'.

    Raises:
        ValueError: Si falta la columna 'Team'.
    """

    # Validació de columna necessària
    if "Team" not in resum_1996_2025.columns:
        raise ValueError("El DataFrame no conté la columna 'Team'.")

    # Còpia per evitar modificar el DataFrame original
    resum = resum_1996_2025.copy()

    # Mapeig de capacitat d’estadis segons equip
    resum["stadium_capacity"] = resum["Team"].map(stadium_capacity)

    return resum

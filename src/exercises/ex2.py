# ---------------------------------------------------------------------------
# Autor:      Mario Pareja Nieto
# Data:       Maig 2026
# Centre:     IOC - CE IABD (Intel·ligència Artificial i Big Data)
# Mòdul:      5073 - Programació en Intel·ligència Artificial
# Unitat:     U5 - Gestió de projectes d'intel·ligència artificial
# ---------------------------------------------------------------------------
"""
Exercici 2 - Partits totals jugats per equip.

Funcions:
    - total_matches: Calcula el total de partits jugats per cada equip.
    - plot_matches_team_total: Visualitza el total de partits per equip.
"""

import os  # Gestió de rutes i creació de directoris

import pandas as pd  # Manipulació de dades en format DataFrame
import matplotlib.pyplot as plt  # Generació de gràfiques
from matplotlib.patches import Patch  # Llegendes personalitzades per gràfiques

import Config  # Configuració global del projecte (nom alumne, rutes, etc.)


def total_matches(data: pd.DataFrame) -> pd.DataFrame:
    """
    Calcula el total de partits jugats per cada equip (local + visitant).

    Args:
        data (pd.DataFrame): DataFrame amb les columnes 'HomeTeam' i 'AwayTeam'.

    Returns:
        pd.DataFrame: DataFrame amb columnes 'Team' i 'TotalMatches',
                      ordenat de més a menys partits.

    Raises:
        ValueError: Si falten les columnes necessàries.
    """

    # Columnes obligatòries per poder calcular els partits
    required = {"HomeTeam", "AwayTeam"}

    # Validació d'estructura del DataFrame
    if not required.issubset(data.columns):
        missing = required - set(data.columns)
        raise ValueError(f"Falten columnes al DataFrame: {missing}")

    # Comptatge de partits com a local
    home_counts = data["HomeTeam"].value_counts()

    # Comptatge de partits com a visitant
    away_counts = data["AwayTeam"].value_counts()

    # Suma total de partits per equip (local + visitant)
    total = home_counts.add(away_counts, fill_value=0).astype(int)

    # Conversió a DataFrame estructurat
    matches_team_total = total.reset_index()
    matches_team_total.columns = ["Team", "TotalMatches"]

    # Ordenació descendent per nombre de partits
    matches_team_total = matches_team_total.sort_values(
        "TotalMatches", ascending=False
    ).reset_index(drop=True)

    return matches_team_total


def plot_matches_team_total(matches_team_total: pd.DataFrame) -> None:
    """
    Genera un gràfic de barres amb el total de partits jugats per cada equip.
    Destaca en verd els equips que sempre han estat a Primera Divisió.

    La imatge es guarda automàticament a img/.

    Args:
        matches_team_total (pd.DataFrame): DataFrame amb 'Team' i 'TotalMatches'.

    Returns:
        None

    Raises:
        ValueError: Si falten les columnes requerides.
    """

    # Validació de columnes necessàries per a la visualització
    required = {"Team", "TotalMatches"}
    if not required.issubset(matches_team_total.columns):
        missing = required - set(matches_team_total.columns)
        raise ValueError(f"Falten columnes al DataFrame: {missing}")

    # Valor màxim de partits (equips sempre presents a Primera)
    max_matches = matches_team_total["TotalMatches"].max()

    # Assignació de colors segons condició
    colors = [
        "#2ecc71" if v == max_matches else "#4C72B0"
        for v in matches_team_total["TotalMatches"]
    ]

    # Creació de la figura
    fig, ax = plt.subplots(figsize=(18, 6))

    # Gràfic de barres principal
    ax.bar(
        matches_team_total["Team"],
        matches_team_total["TotalMatches"],
        color=colors
    )

    # Títols i etiquetes
    ax.set_title(
        "Total de partits jugats per equip a La Liga",
        fontsize=14,
        fontweight="bold"
    )
    ax.set_xlabel("Equip", fontsize=11)
    ax.set_ylabel("Nombre de partits", fontsize=11)

    # Rotació dels noms dels equips per millor llegibilitat
    ax.tick_params(axis="x", rotation=90)

    # Peu de figura amb nom de l’alumne (configuració global)
    fig.text(0.5, 0.01, Config.nom_alumne,
             ha="center", fontsize=9, color="gray")

    # Llegenda manual per explicar colors del gràfic
    legend_elements = [
        Patch(facecolor="#2ecc71", label="Sempre a Primera Divisió"),
        Patch(facecolor="#4C72B0", label="Altres equips"),
    ]
    ax.legend(handles=legend_elements)

    # Ajust de layout per evitar solapaments
    plt.tight_layout()

    # Creació del directori de sortida si no existeix
    os.makedirs(Config.IMG_DIR, exist_ok=True)

    # Guardat de la figura amb nom únic
    plt.savefig(
        os.path.join(
            Config.IMG_DIR,
            f"grafica_ex2_{Config.nom_alumne}_{Config.date_time}.png"
        )
    )

    # Mostra la gràfica per pantalla
    plt.show()

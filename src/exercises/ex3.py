# ---------------------------------------------------------------------------
# Autor:      Mario Pareja Nieto
# Data:       Maig 2026
# Centre:     IOC - CE IABD (Intel·ligència Artificial i Big Data)
# Mòdul:      5073 - Programació en Intel·ligència Artificial
# Unitat:     U5 - Gestió de projectes d'intel·ligència artificial
# ---------------------------------------------------------------------------
"""
Exercici 3 - Distribució de gols.

Funcions:
    - goal_distribution: Calcula la distribució de gols locals i visitants.
    - plot_goal_distribution: Visualitza la distribució de gols.
"""

import os  # Gestió de rutes i directoris del sistema

import pandas as pd  # Manipulació de dades amb DataFrames
import matplotlib.pyplot as plt  # Creació de gràfiques

import Config  # Configuració global del projecte (nom alumne, rutes, etc.)


def goal_distribution(data: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Calcula la distribució de gols marcats pels equips locals i visitants.

    Args:
        data (pd.DataFrame): DataFrame amb les columnes 'FTHG' i 'FTAG'.

    Returns:
        tuple[pd.DataFrame, pd.DataFrame]:
            - distribució de gols locals
            - distribució de gols visitants

    Raises:
        ValueError: Si falten columnes obligatòries.
    """

    # Columnes necessàries per al càlcul
    required = {"FTHG", "FTAG"}

    # Validació del DataFrame
    if not required.issubset(data.columns):
        missing = required - set(data.columns)
        raise ValueError(f"Falten columnes al DataFrame: {missing}")

    # Distribució de gols dels equips locals
    distr_gols_locals = (
        data["FTHG"].value_counts()  # Comptem quants partits per cada nombre de gols
        .sort_index()               # Ordenem per nombre de gols
        .rename_axis("Gols")        # Nom de l'índex
        .reset_index(name="Partits")  # Convertim a DataFrame
        .set_index("Gols")          # Tornem a posar gols com a índex
    )

    # Distribució de gols dels equips visitants
    distr_gols_visitants = (
        data["FTAG"].value_counts()
        .sort_index()
        .rename_axis("Gols")
        .reset_index(name="Partits")
        .set_index("Gols")
    )

    return distr_gols_locals, distr_gols_visitants


def plot_goal_distribution(
    distr_gols_locals: pd.DataFrame,
    distr_gols_visitants: pd.DataFrame
) -> None:
    """
    Genera dos gràfics de barres per mostrar la distribució de gols
    dels equips locals i visitants.

    La imatge es guarda automàticament a img/.

    Args:
        distr_gols_locals (pd.DataFrame): Distribució gols locals.
        distr_gols_visitants (pd.DataFrame): Distribució gols visitants.

    Returns:
        None
    """

    # Creació de figura amb dos subgràfics
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    # Títol general de la figura
    fig.suptitle("Distribució de gols per partit",
                 fontsize=14, fontweight="bold")

    # Peu de figura amb nom de l’alumne
    fig.text(0.5, 0.01, Config.nom_alumne,
             ha="center", fontsize=9, color="gray")

    # Gràfic de gols dels equips locals
    axes[0].bar(
        distr_gols_locals.index,
        distr_gols_locals["Partits"],
        color="#4C72B0",
        alpha=0.8
    )
    axes[0].set_title("Gols equip local (FTHG)")
    axes[0].set_xlabel("Nombre de gols")
    axes[0].set_ylabel("Nombre de partits")

    # Gràfic de gols dels equips visitants
    axes[1].bar(
        distr_gols_visitants.index,
        distr_gols_visitants["Partits"],
        color="#DD8452",
        alpha=0.8
    )
    axes[1].set_title("Gols equip visitant (FTAG)")
    axes[1].set_xlabel("Nombre de gols")
    axes[1].set_ylabel("Nombre de partits")

    # Ajust automàtic del layout
    plt.tight_layout()

    # Creació del directori de sortida si no existeix
    os.makedirs(Config.IMG_DIR, exist_ok=True)

    # Guardat de la figura amb nom únic
    plt.savefig(
        os.path.join(
            Config.IMG_DIR,
            f"grafica_ex3_{Config.nom_alumne}_{Config.date_time}.png"
        )
    )

    # Mostra la gràfica
    plt.show()
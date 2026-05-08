# ---------------------------------------------------------------------------
# Autor:      Mario Pareja Nieto
# Data:       Maig 2026
# Centre:     IOC - CE IABD (Intel·ligència Artificial i Big Data)
# Mòdul:      5073 - Programació en Intel·ligència Artificial
# Unitat:     U5 - Gestió de projectes d'intel·ligència artificial
# ---------------------------------------------------------------------------
"""
Exercici 4 - Partits guanyats a casa/fora/empat.

Funcions:
    - ftr: Calcula el número de partits guanyats per locals, visitants i empats.
    - plot_ftr: Visualitza els resultats finals.
"""

import os  # Gestió de rutes i directoris

import pandas as pd  # Manipulació de dades amb DataFrames
import matplotlib.pyplot as plt  # Generació de gràfiques

import Config  # Configuració global del projecte (nom alumne, rutes, etc.)


def ftr(data: pd.DataFrame) -> pd.DataFrame:
    """
    Calcula el número de partits guanyats pels locals (H),
    pels visitants (A) i empatats (D).

    Args:
        data (pd.DataFrame): DataFrame amb la columna 'FTR'.

    Returns:
        pd.DataFrame: DataFrame amb columnes 'Resultat' i 'Partits'.

    Raises:
        ValueError: Si falta la columna 'FTR'.
    """

    # Validació de columna obligatòria
    if "FTR" not in data.columns:
        raise ValueError("El DataFrame no conté la columna 'FTR'.")

    # Comptatge de resultats finals (H = local, A = visitant, D = empat)
    ftr_counts = (
        data["FTR"].value_counts()  # Comptem resultats
        .reindex(["H", "A", "D"])   # Assegurem ordre consistent
        .reset_index()              # Convertim a DataFrame
    )

    # Reanomenem columnes per claredat
    ftr_counts.columns = ["Resultat", "Partits"]

    return ftr_counts


def plot_ftr(ftr_data: pd.DataFrame) -> None:
    """
    Genera un gràfic de barres amb el nombre de partits per resultat final.

    La imatge es guarda automàticament a img/.

    Args:
        ftr_data (pd.DataFrame): DataFrame amb 'Resultat' i 'Partits'.

    Returns:
        None

    Raises:
        ValueError: Si falten columnes necessàries.
    """

    # Validació d'estructura del DataFrame
    required = {"Resultat", "Partits"}
    if not required.issubset(ftr_data.columns):
        missing = required - set(ftr_data.columns)
        raise ValueError(f"Falten columnes al DataFrame: {missing}")

    # Colors associats a cada tipus de resultat
    colors = ["#4C72B0", "#DD8452", "#55A868"]

    # Etiquetes descriptives dels resultats
    labels = {
        "H": "Local guanya",
        "A": "Visitant guanya",
        "D": "Empat"
    }

    # Creació de la figura
    fig, ax = plt.subplots(figsize=(7, 5))

    # Gràfic de barres
    bars = ax.bar(
        ftr_data["Resultat"],
        ftr_data["Partits"],
        color=colors
    )

    # Títols i etiquetes
    ax.set_title(
        "Resultats finals a La Liga (1995-2025)",
        fontsize=14,
        fontweight="bold"
    )
    ax.set_xlabel("Resultat", fontsize=11)
    ax.set_ylabel("Nombre de partits", fontsize=11)

    # Substitució de codis per etiquetes més descriptives
    ax.set_xticks([0, 1, 2])
    ax.set_xticklabels([labels.get(r, r) for r in ftr_data["Resultat"]])

    # Peu de figura amb nom de l’alumne
    fig.text(0.5, 0.01, Config.nom_alumne,
             ha="center", fontsize=9, color="gray")

    # Etiquetes numèriques sobre cada barra
    for bar in bars:
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 20,
            str(int(bar.get_height())),
            ha="center",
            fontsize=10
        )

    # Ajust del layout
    plt.tight_layout()

    # Creació del directori de sortida si no existeix
    os.makedirs(Config.IMG_DIR, exist_ok=True)

    # Guardat de la figura
    plt.savefig(
        os.path.join(
            Config.IMG_DIR,
            f"grafica_ex4_{Config.nom_alumne}_{Config.date_time}.png"
        )
    )

    # Mostra la gràfica
    plt.show()

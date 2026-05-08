# ---------------------------------------------------------------------------
# Autor:      Mario Pareja Nieto
# Data:       Maig 2026
# Centre:     IOC - CE IABD (Intel·ligència Artificial i Big Data)
# Mòdul:      5073 - Programació en Intel·ligència Artificial
# Unitat:     U5 - Gestió de projectes d'intel·ligència artificial
# ---------------------------------------------------------------------------
"""
Exercici 1 - Càrrega del dataset i anàlisi exploratori de les dades (EDA).

Funcions:
    - select_file: Obre un diàleg per seleccionar el fitxer CSV.
    - load_and_eda: Carrega el dataset i fa una exploració inicial.
    - plot_home_away_goals: Visualitza la distribució de gols locals i visitants.
"""

import os  # Gestió de fitxers i directoris del sistema operatiu
import tkinter as tk  # GUI per seleccionar fitxers
from tkinter import filedialog  # Diàleg de selecció de fitxers

import pandas as pd  # Manipulació de dades en format DataFrame
import matplotlib.pyplot as plt  # Generació de gràfiques

import Config  # Configuració global del projecte (rutes, nom alumne, etc.)

# Columnes opcionals que es poden eliminar si existeixen al dataset
_COLS_TO_DROP: list[str] = ["HTHG", "HTAG", "HTR"]


def select_file() -> str:
    """
    Obre una finestra de diàleg per seleccionar un fitxer CSV.

    Returns:
        str: Ruta al fitxer seleccionat.

    Raises:
        SystemExit: Si l'usuari cancel·la la selecció.
    """
    root = tk.Tk()  # Inicialitza la finestra principal de Tkinter
    root.withdraw()  # Oculta la finestra principal (només volem el diàleg)

    # Diàleg per seleccionar fitxer CSV
    file_path = filedialog.askopenfilename(
        title="Selecciona el dataset LaLiga",
        filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
    )

    # Si no es selecciona cap fitxer, s'atura l'execució
    if not file_path:
        raise SystemExit("No s'ha seleccionat cap fitxer. Sortint...")

    return file_path


def load_and_eda(file: str) -> pd.DataFrame:
    """
    Carrega el dataset des del fitxer indicat, valida estructura bàsica
    i elimina columnes no necessàries.

    Args:
        file (str): Ruta al fitxer CSV del dataset LaLiga.

    Returns:
        pd.DataFrame: DataFrame net amb les columnes rellevants.

    Raises:
        FileNotFoundError: Si el fitxer no existeix.
        ValueError: Si falten columnes obligatòries.
    """

    # Comprovació d'existència del fitxer
    if not os.path.exists(file):
        raise FileNotFoundError(f"No s'ha trobat el fitxer: {file}")

    # Lectura del dataset CSV
    data: pd.DataFrame = pd.read_csv(file)

    # Columnes mínimes requerides per garantir consistència del dataset
    expected_cols = {"FTHG", "FTAG", "FTR"}

    # Validació d'estructura
    if not expected_cols.issubset(data.columns):
        missing = expected_cols - set(data.columns)
        raise ValueError(f"El dataset no conté les columnes esperades: {missing}")

    # Eliminació de columnes no necessàries si existeixen
    cols_present = [c for c in _COLS_TO_DROP if c in data.columns]
    data = data.drop(columns=cols_present)

    return data


def plot_home_away_goals(data: pd.DataFrame) -> None:
    """
    Genera dos boxplots per comparar gols dels equips locals i visitants.
    Guarda la imatge generada a la carpeta img del projecte.

    Args:
        data (pd.DataFrame): Dataset amb columnes FTHG i FTAG.

    Returns:
        None

    Raises:
        ValueError: Si falten les columnes necessàries.
    """

    # Validació de columnes necessàries per a la visualització
    required = {"FTHG", "FTAG"}
    if not required.issubset(data.columns):
        missing = required - set(data.columns)
        raise ValueError(f"Falten columnes al DataFrame: {missing}")

    # Creació de la figura amb dos subgràfics
    fig, axes = plt.subplots(1, 2, figsize=(10, 6))
    fig.suptitle("Distribució de gols: Local vs Visitant",
                 fontsize=14, fontweight="bold")

    # Afegim peu de figura amb el nom de l’alumne (configuració global)
    fig.text(0.5, 0.01, Config.nom_alumne,
             ha="center", fontsize=9, color="gray")

    # Boxplot gols locals
    axes[0].boxplot(data["FTHG"].dropna(), patch_artist=True,
                    boxprops=dict(facecolor="#4C72B0", alpha=0.7))
    axes[0].set_title("Gols equip local (FTHG)")
    axes[0].set_ylabel("Nombre de gols")
    axes[0].set_xlabel("Local")

    # Boxplot gols visitants
    axes[1].boxplot(data["FTAG"].dropna(), patch_artist=True,
                    boxprops=dict(facecolor="#DD8452", alpha=0.7))
    axes[1].set_title("Gols equip visitant (FTAG)")
    axes[1].set_ylabel("Nombre de gols")
    axes[1].set_xlabel("Visitant")

    # Ajust de layout per evitar solapaments
    plt.tight_layout()

    # Creació de directori de sortida si no existeix
    os.makedirs(Config.IMG_DIR, exist_ok=True)

    # Guardat de la figura amb nom únic (usuari + timestamp)
    plt.savefig(
        os.path.join(
            Config.IMG_DIR,
            f"grafica_ex1_{Config.nom_alumne}_{Config.date_time}.png"
        )
    )

    # Mostra la gràfica per pantalla
    plt.show()

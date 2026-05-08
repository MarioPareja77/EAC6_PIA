# ---------------------------------------------------------------------------
# Autor:      Mario Pareja Nieto
# Data:       Maig 2026
# Centre:     IOC - CE IABD (Intel·ligència Artificial i Big Data)
# Mòdul:      5073 - Programació en Intel·ligència Artificial
# Unitat:     U5 - Gestió de projectes d'intel·ligència artificial
# ---------------------------------------------------------------------------
"""
Exercici 7 - Model de clústers KMeans.

Funcions:
    - model_clusters: Entrena un model KMeans i el guarda a disc.
    - assignacio_clusters: Afegeix la columna de clúster assignat al dataset.
    - plot_clusters: Visualitza els clústers amb dos atributs.
"""

import os  # Gestió de rutes i directoris del sistema
import pickle  # Serialització del model entrenat

import pandas as pd  # Manipulació de dades amb DataFrames
import matplotlib.pyplot as plt  # Visualització de dades

from sklearn.preprocessing import StandardScaler  # Normalització de dades
from sklearn.cluster import KMeans  # Algorisme de clustering

import Config  # Configuració global del projecte (rutes, nom alumne, etc.)

# Columnes utilitzades per entrenar el model de clústers
_CLUSTER_COLS: list[str] = [
    "points",
    "home_goals",
    "away_goals",
    "total_goals",
    "stadium_capacity"
]


def model_clusters(df: pd.DataFrame, num_clusters: int) -> dict:
    """
    Entrena un model KMeans sobre el dataset resum i el guarda a disc.

    Args:
        df (pd.DataFrame): Dataset amb variables numèriques.
        num_clusters (int): Nombre de clústers (3 o 4).

    Returns:
        dict: Diccionari amb scaler, model KMeans i paràmetres.

    Raises:
        ValueError: Si falten columnes necessàries.
    """

    # Validació de columnes necessàries per al model
    missing = [c for c in _CLUSTER_COLS if c not in df.columns]
    if missing:
        raise ValueError(f"Falten columnes al DataFrame: {missing}")

    # Selecció de variables i eliminació de valors nuls
    x = df[_CLUSTER_COLS].dropna()

    # Normalització de dades per millorar KMeans
    scaler = StandardScaler()
    x_scaled = scaler.fit_transform(x)

    # Entrenament del model KMeans
    kmeans = KMeans(
        n_clusters=num_clusters,
        random_state=42,
        n_init=10
    )
    kmeans.fit(x_scaled)

    # Diccionari del model complet (pipeline simplificat)
    model_dict = {
        "scaler": scaler,
        "num_clusters": num_clusters,
        "kmeans": kmeans
    }

    # Creació de directori de models si no existeix
    os.makedirs(Config.MODEL_DIR, exist_ok=True)

    # Guardat del model en disc
    model_path = os.path.join(Config.MODEL_DIR, f"model_{num_clusters}.pkl")
    with open(model_path, "wb") as f:
        pickle.dump(model_dict, f)

    return model_dict


def assignacio_clusters(df: pd.DataFrame, model_dict: dict) -> pd.DataFrame:
    """
    Afegeix al dataset una columna 'cluster' amb l'assignació del model.

    Args:
        df (pd.DataFrame): Dataset amb variables d’entrada.
        model_dict (dict): Model entrenat amb scaler i KMeans.

    Returns:
        pd.DataFrame: Dataset amb columna 'cluster'.
    """

    # Còpia per evitar modificar el DataFrame original
    df = df.copy()

    # Preparació de dades (substitució de nuls per 0)
    x = df[_CLUSTER_COLS].fillna(0)

    # Normalització amb el mateix scaler entrenat
    x_scaled = model_dict["scaler"].transform(x)

    # Predicció del clúster
    df["cluster"] = model_dict["kmeans"].predict(x_scaled)

    return df


def plot_clusters(df: pd.DataFrame, attr1: str, attr2: str) -> None:
    """
    Genera un scatter plot dels equips segons dos atributs i clúster.

    Args:
        df (pd.DataFrame): Dataset amb columna 'cluster'.
        attr1 (str): Variable per eix X.
        attr2 (str): Variable per eix Y.

    Returns:
        None

    Raises:
        ValueError: Si falten columnes necessàries.
    """

    # Validació de columnes requerides
    required = {"cluster", "Team", attr1, attr2}
    if not required.issubset(df.columns):
        missing = required - set(df.columns)
        raise ValueError(f"Falten columnes al DataFrame: {missing}")

    # Creació de figura
    fig, ax = plt.subplots(figsize=(10, 6))

    # Paleta de colors per clústers
    colors = ["#4C72B0", "#DD8452", "#2ecc71", "#e74c3c"]

    # Representació de cada clúster
    for cluster_id in sorted(df["cluster"].unique()):
        subset = df[df["cluster"] == cluster_id]

        ax.scatter(
            subset[attr1],
            subset[attr2],
            label=f"Clúster {cluster_id}",
            color=colors[cluster_id % len(colors)],
            s=80,
            alpha=0.8
        )

        # Etiquetatge dels equips
        for _, row in subset.iterrows():
            ax.annotate(
                row["Team"],
                (row[attr1], row[attr2]),
                fontsize=6,
                alpha=0.7
            )

    # Títol i etiquetes
    ax.set_title(f"Clústers: {attr1} vs {attr2}",
                 fontsize=13, fontweight="bold")
    ax.set_xlabel(attr1, fontsize=11)
    ax.set_ylabel(attr2, fontsize=11)
    ax.legend()

    # Peu de figura amb nom alumne
    fig.text(0.5, 0.01, Config.nom_alumne,
             ha="center", fontsize=9, color="gray")

    # Ajust del layout
    plt.tight_layout()

    # Creació del directori de sortida
    os.makedirs(Config.IMG_DIR, exist_ok=True)

    # Guardat de la imatge
    num_clusters = df["cluster"].nunique()
    plt.savefig(os.path.join(
        Config.IMG_DIR,
        f"grafica_ex7_{attr1}_{attr2}_{num_clusters}clusters_{Config.nom_alumne}_{Config.date_time}.png"
    ))

    # Mostra del gràfic
    plt.show()


def predict_cluster(new_data: pd.DataFrame, model_path: str) -> pd.DataFrame:
    """
    Prediu el clúster d’un nou equip utilitzant un model guardat.

    Args:
        new_data (pd.DataFrame): Dades del nou equip.
        model_path (str): Ruta del model .pkl.

    Returns:
        pd.DataFrame: Dataset amb columna 'cluster'.

    Raises:
        FileNotFoundError: Si el model no existeix.
    """

    # Comprovació d'existència del model
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"No s'ha trobat el model: {model_path}")

    # Càrrega del model serialitzat
    with open(model_path, "rb") as f:
        model_dict = pickle.load(f)

    # Predicció utilitzant el mateix pipeline d'entrenament
    return assignacio_clusters(new_data, model_dict)

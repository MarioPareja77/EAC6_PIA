# ---------------------------------------------------------------------------
# Autor:      Mario Pareja Nieto
# Data:       Maig 2026
# Centre:     IOC - CE IABD (Intel·ligència Artificial i Big Data)
# Mòdul:      5073 - Programació en Intel·ligència Artificial
# Unitat:     U5 - Gestió de projectes d'intel·ligència artificial
# ---------------------------------------------------------------------------
"""
main.py - Punt d'entrada del projecte EAC6 LaLiga.

Executa de forma seqüencial tots els exercicis de l'EAC.
"""

import sys  # Permet modificar el path d'execució del projecte
import os   # Gestió de rutes del sistema operatiu

# Afegim la carpeta exercises i l'arrel del projecte al path
# Això permet importar mòduls interns sense problemes de rutes
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(BASE_DIR)
sys.path.insert(0, os.path.join(BASE_DIR, 'exercises'))
sys.path.insert(0, ROOT_DIR)

import pandas as pd  # Biblioteca per a manipulació de dades

# Importació de funcions dels diferents exercicis del projecte
from ex1 import select_file, load_and_eda, plot_home_away_goals
from ex2 import total_matches, plot_matches_team_total
from ex3 import goal_distribution, plot_goal_distribution
from ex4 import ftr, plot_ftr
from ex5 import add_points, fun_total_points, guanyador_historic
from ex6 import (fun_total_goals, fun_total_goals_by_team,
                 fun_resum_1996_2025, add_stadium_capacity)
from ex7 import model_clusters, assignacio_clusters, plot_clusters, predict_cluster

# Diccionari amb la capacitat dels estadis per equip
# S'utilitza per enriquir el dataset amb una variable contextual
STADIUM_CAPACITY = {
    'Alaves': 19840, 'Albacete': 17524, 'Almeria': 18331,
    'Ath Bilbao': 53331, 'Ath Madrid': 68456, 'Barcelona': 99354,
    'Betis': 60270, 'Cadiz': 21094, 'Celta': 29000, 'Compostela': 16666,
    'Cordoba': 20989, 'Eibar': 8164, 'Elche': 36017, 'Espanol': 40500,
    'Extremadura': 11580, 'Getafe': 17393, 'Gimnastic': 14600,
    'Girona': 11810, 'Granada': 19336, 'Hercules': 29500, 'Huesca': 9100,
    'La Coruna': 32490, 'Las Palmas': 32400, 'Leganes': 12454,
    'Levante': 26354, 'Logrones': 16000, 'Malaga': 30044, 'Mallorca': 23142,
    'Merida': 14600, 'Murcia': 31179, 'Numancia': 8261, 'Osasuna': 23576,
    'Oviedo': 30500, 'Real Madrid': 81044, 'Recreativo': 21670,
    'Salamanca': 17341, 'Santander': 22222, 'Sevilla': 43883,
    'Sociedad': 39500, 'Sp Gijon': 29029, 'Tenerife': 22824,
    'Valencia': 48600, 'Valladolid': 27618, 'Vallecano': 14505,
    'Villareal': 22500, 'Villarreal': 22500, 'Xerez': 20523, 'Zaragoza': 20000
}


def main() -> None:
    """Executa tots els exercicis de l'EAC de forma seqüencial."""

    # -------------------------------------------------------------------------
    # EX 1 - Càrrega del dataset i EDA
    # -------------------------------------------------------------------------
    print("="*60)  # Separador visual per consola
    print("EX 1 - Càrrega del dataset i anàlisi exploratòria")
    print("="*60)

    file = select_file()  # Selecció del fitxer de dades
    data = load_and_eda(file)  # Càrrega i exploració inicial del dataset

    # Mostra informació bàsica del dataset
    print("=== Primers registres ===")
    print(data.head())
    print("\n=== Últims registres ===")
    print(data.tail())
    print("\n=== Informació general ===")
    print(data.info())
    print("\n=== Estadístiques descriptives ===")
    print(data.describe())
    print("\n=== Valors nuls per columna ===")
    print(data.isnull().sum())

    # Visualització de gols a casa i fora
    plot_home_away_goals(data)

    # -------------------------------------------------------------------------
    # EX 2 - Partits totals jugats
    # -------------------------------------------------------------------------
    print("\n" + "="*60)
    print("EX 2 - Partits totals jugats")
    print("="*60)

    matches_team_total = total_matches(data)  # Càlcul de partits per equip

    # Top 10 equips amb més partits jugats
    print("=== Top 10 equips amb més partits jugats ===")
    print(matches_team_total.head(10).to_string(index=False))

    # Equips amb participació completa a Primera Divisió
    max_matches = matches_team_total["TotalMatches"].max()
    always_first = matches_team_total[matches_team_total["TotalMatches"] == max_matches]
    print(f"\n=== Equips sempre a Primera Divisió ({max_matches} partits) ===")
    print(always_first["Team"].to_string(index=False))

    plot_matches_team_total(matches_team_total)

    # -------------------------------------------------------------------------
    # EX 3 - Distribució de gols
    # -------------------------------------------------------------------------
    print("\n" + "="*60)
    print("EX 3 - Distribució de gols")
    print("="*60)

    distr_locals, distr_visitants = goal_distribution(data)

    print("=== Distribució gols locals ===")
    print(distr_locals)
    print("\n=== Distribució gols visitants ===")
    print(distr_visitants)

    plot_goal_distribution(distr_locals, distr_visitants)

    # -------------------------------------------------------------------------
    # EX 4 - Resultats finals (FTR)
    # -------------------------------------------------------------------------
    print("\n" + "="*60)
    print("EX 4 - Resultats finals (FTR)")
    print("="*60)

    ftr_data = ftr(data)  # Càlcul de victòries locals/visitants/empats
    print(ftr_data.to_string(index=False))
    plot_ftr(ftr_data)

    # -------------------------------------------------------------------------
    # EX 5 - Classificació global 1995-2025
    # -------------------------------------------------------------------------
    print("\n" + "="*60)
    print("EX 5 - Classificació global 1995-2025")
    print("="*60)

    data = add_points(data)  # Afegim punts segons resultats

    print("=== Primers 10 registres amb punts ===")
    print(data.head(10))

    total_points_by_team, df_total_points_by_team = fun_total_points(data)

    print("\n=== Top 10 equips per punts ===")
    print(df_total_points_by_team.head(10).to_string(index=False))

    guanyador = guanyador_historic(df_total_points_by_team)
    print(f"\n=== Guanyador històric: {guanyador} ===")

    # -------------------------------------------------------------------------
    # EX 6 - Resum estadístic i capacitat estadis
    # -------------------------------------------------------------------------
    print("\n" + "="*60)
    print("EX 6 - Dataframe resum 1996-2025")
    print("="*60)

    home_goals, away_goals, total_goals = fun_total_goals(data)

    print(f"Gols locals: {home_goals} | Gols visitants: {away_goals} | Total: {total_goals}")

    home_goals_by_team, away_goals_by_team, total_goals_by_team = fun_total_goals_by_team(data)

    print("\n=== Top 10 equips per gols locals ===")
    print(home_goals_by_team.head(10).to_string(index=False))
    print("\n=== Top 10 equips per gols visitants ===")
    print(away_goals_by_team.head(10).to_string(index=False))
    print("\n=== Top 10 equips per gols totals ===")
    print(total_goals_by_team.head(10).to_string(index=False))

    resum = fun_resum_1996_2025(
        df_total_points_by_team,
        home_goals_by_team,
        away_goals_by_team,
        total_goals_by_team
    )

    print("\n=== Primers valors del resum (sense capacitat) ===")
    print(resum.head().to_string(index=False))

    resum = add_stadium_capacity(resum, STADIUM_CAPACITY)

    print("\n=== Primers valors del resum (amb capacitat estadi) ===")
    print(resum.head().to_string(index=False))

    # -------------------------------------------------------------------------
    # EX 7 - Model de clustering
    # -------------------------------------------------------------------------
    print("\n" + "="*60)
    print("EX 7 - Model de clústers")
    print("="*60)

    model_3 = model_clusters(resum, 3)
    resum_3 = assignacio_clusters(resum, model_3)

    print("=== Labels amb 3 clústers ===")
    print(resum_3[["Team", "cluster"]].to_string(index=False))

    plot_clusters(resum_3, "total_goals", "points")
    plot_clusters(resum_3, "stadium_capacity", "points")

    model_4 = model_clusters(resum, 4)
    resum_4 = assignacio_clusters(resum, model_4)

    print("\n=== Labels amb 4 clústers ===")
    print(resum_4[["Team", "cluster"]].to_string(index=False))

    plot_clusters(resum_4, "total_goals", "points")
    plot_clusters(resum_4, "stadium_capacity", "points")

    best_cluster = resum_4.groupby("cluster")["points"].mean().idxmax()
    best_teams = resum_4[resum_4["cluster"] == best_cluster]

    print(f"\n=== Clúster dels millors ({len(best_teams)} equips) ===")
    print(best_teams["Team"].to_string(index=False))

    # Predicció d'un equip nou amb el model entrenat
    print("\n=== Predicció clúster equip 'Europa' ===")

    new_team = pd.DataFrame({
        "team_name": ["Europa"],
        "Team": ["Europa"],
        "points": [1150],
        "home_goals": [650],
        "away_goals": [440],
        "total_goals": [1090],
        "stadium_capacity": [28000]
    })

    new_team_pred = predict_cluster(new_team, os.path.join(ROOT_DIR, "model", "model_4.pkl"))
    print(f"Clúster assignat: {new_team_pred['cluster'].values[0]}")


if __name__ == "__main__":
    main()

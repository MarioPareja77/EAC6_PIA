# ---------------------------------------------------------------------------
# Autor:      Mario Pareja Nieto
# Data:       Maig 2026
# Centre:     IOC - CE IABD (Intel·ligència Artificial i Big Data)
# Mòdul:      5073 - Programació en Intel·ligència Artificial
# Unitat:     U5 - Gestió de projectes d'intel·ligència artificial
# ---------------------------------------------------------------------------
"""
Configuració global del projecte LaLiga EAC6.
"""

import os  # Importa el mòdul per gestionar rutes del sistema operatiu
from datetime import datetime  # Importa datetime per generar marques de temps

# Nom de l’alumne sense espais per facilitar l’ús en fitxers o identificadors
nom_alumne: str = "MarioParejaNieto"

# Data i hora actual en format compacte per identificació de processos o execucions
date_time: str = datetime.now().strftime('%Y%m%d_%H%M%S')

# RUTA ARREL DEL PROJECTE:
# Es calcula a partir de la ubicació del fitxer actual (__file__)
# Això permet que el codi sigui portable sense rutes fixes
ROOT_DIR: str = os.path.dirname(os.path.abspath(__file__))

# Directori on es guarden les imatges del projecte
IMG_DIR: str = os.path.join(ROOT_DIR, "img")

# Directori on es guarden els models d'IA o fitxers entrenats
MODEL_DIR: str = os.path.join(ROOT_DIR, "model")
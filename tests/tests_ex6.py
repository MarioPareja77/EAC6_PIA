# ---------------------------------------------------------------------------
# Autor:      Mario Pareja Nieto
# Data:       Maig 2026
# Centre:     IOC - CE IABD (Intel·ligència Artificial i Big Data)
# Mòdul:      5073 - Programació en Intel·ligència Artificial
# Unitat:     U5 - Gestió de projectes d'intel·ligència artificial
# ---------------------------------------------------------------------------
"""
Tests unitaris per a l'Exercici 6 (ex6.py).

Cobreixen la funció fun_total_goals segons el que demana l'Ex11.
"""

import sys  # Permet modificar el path per importar mòduls del projecte
import os   # Gestió de rutes del sistema operatiu

# Afegim la ruta dels exercicis perquè pytest pugui importar ex6 correctament
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src', 'exercises'))

import pytest  # Framework de testing unitari
import pandas as pd  # Manipulació de DataFrames

from ex6 import fun_total_goals  # Funció a testar


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture
def sample_data() -> pd.DataFrame:
    """DataFrame mínim vàlid amb gols locals i visitants."""
    return pd.DataFrame({
        "FTHG": [1, 2, 0, 3, 1],  # Gols locals
        "FTAG": [0, 1, 2, 1, 0],  # Gols visitants
    })


@pytest.fixture
def data_with_nulls() -> pd.DataFrame:
    """DataFrame amb valors nuls per validar robustesa."""
    return pd.DataFrame({
        "FTHG": [1, None, 0, 3],
        "FTAG": [0, 1, None, 1],
    })


# ---------------------------------------------------------------------------
# Tests: fun_total_goals
# ---------------------------------------------------------------------------

class TestFunTotalGoals:

    def test_returns_tuple_of_three_ints(self, sample_data):
        """Ha de retornar una tupla de tres enters."""
        result = fun_total_goals(sample_data)
        assert isinstance(result, tuple)
        assert len(result) == 3
        assert all(isinstance(v, int) for v in result)

    def test_correct_home_goals(self, sample_data):
        """Els gols locals han de ser la suma de FTHG."""
        home_goals, _, _ = fun_total_goals(sample_data)
        assert home_goals == 7  # 1+2+0+3+1

    def test_correct_away_goals(self, sample_data):
        """Els gols visitants han de ser la suma de FTAG."""
        _, away_goals, _ = fun_total_goals(sample_data)
        assert away_goals == 4  # 0+1+2+1+0

    def test_total_is_sum_of_home_and_away(self, sample_data):
        """El total ha de ser la suma dels gols locals i visitants."""
        home_goals, away_goals, total_goals = fun_total_goals(sample_data)
        assert total_goals == home_goals + away_goals

    def test_correct_total_goals(self, sample_data):
        """El total de gols ha de ser 11."""
        _, _, total_goals = fun_total_goals(sample_data)
        assert total_goals == 11

    def test_missing_fthg_raises(self, sample_data):
        """Ha de llançar ValueError si falta la columna FTHG."""
        df = sample_data.drop(columns=["FTHG"])
        with pytest.raises(ValueError):
            fun_total_goals(df)

    def test_missing_ftag_raises(self, sample_data):
        """Ha de llançar ValueError si falta la columna FTAG."""
        df = sample_data.drop(columns=["FTAG"])
        with pytest.raises(ValueError):
            fun_total_goals(df)

    def test_empty_dataframe_returns_zeros(self):
        """Un DataFrame buit ha de retornar (0, 0, 0)."""
        df = pd.DataFrame({"FTHG": [], "FTAG": []})
        result = fun_total_goals(df)
        assert result == (0, 0, 0)

    def test_all_zero_goals(self):
        """Si tots els gols són 0, el resultat ha de ser (0, 0, 0)."""
        df = pd.DataFrame({"FTHG": [0, 0, 0], "FTAG": [0, 0, 0]})
        result = fun_total_goals(df)
        assert result == (0, 0, 0)
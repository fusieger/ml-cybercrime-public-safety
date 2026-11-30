import json
import sys
from pathlib import Path

import joblib
import pandas as pd
import pytest

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

CAMINHO_PAINEL = RAIZ / "data" / "processed" / "modelagem" / "painel_municipal_mensal.csv"
CAMINHO_MODELO = RAIZ / "models" / "random_forest.joblib"
CAMINHO_FEATURES = RAIZ / "models" / "features_modelo.json"


@pytest.fixture(scope="session")
def raiz():
    return RAIZ


@pytest.fixture(scope="session")
def painel():
    return pd.read_csv(CAMINHO_PAINEL)


@pytest.fixture(scope="session")
def features():
    with open(CAMINHO_FEATURES, encoding="utf-8") as arquivo:
        return json.load(arquivo)


@pytest.fixture(scope="session")
def modelo():
    return joblib.load(CAMINHO_MODELO)


@pytest.fixture(scope="session")
def conjunto_teste(painel, features):
    """Reproduz a divisão do notebook: linhas com histórico completo, ano de 2025."""
    base = painel.dropna(subset=["taxa_lag_3", "media_movel_6m"]).copy()
    base = pd.get_dummies(base, columns=["municipio"], drop_first=True)
    teste = base[base["ano"] == 2025]
    return teste[features], teste["taxa_100k_total"], teste

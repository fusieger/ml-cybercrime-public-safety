"""Testes de integração do modelo versionado (models/)."""

import numpy as np
import pytest
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def test_modelo_espera_as_features_registradas(modelo, features):
    assert modelo.n_features_in_ == len(features) == 84
    assert list(modelo.feature_names_in_) == features


def test_modelo_reproduz_metricas_do_artigo(modelo, conjunto_teste):
    X, y, _ = conjunto_teste
    assert len(y) == 936
    previsto = modelo.predict(X)

    assert mean_absolute_error(y, previsto) == pytest.approx(20.21, abs=0.005)
    assert np.sqrt(mean_squared_error(y, previsto)) == pytest.approx(27.96, abs=0.005)
    assert r2_score(y, previsto) == pytest.approx(0.4527, abs=0.00005)


def test_modelo_supera_os_baselines(modelo, conjunto_teste):
    X, y, teste = conjunto_teste
    mae_modelo = mean_absolute_error(y, modelo.predict(X))
    for baseline in ["taxa_lag_1", "media_movel_3m", "media_movel_6m"]:
        assert mae_modelo < mean_absolute_error(y, teste[baseline])

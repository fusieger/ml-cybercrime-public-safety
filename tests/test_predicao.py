"""Testes unitários das funções de inferência e formatação (src/predicao.py)."""

import pandas as pd

from src.predicao import formatar_numero, nome_mes, preparar_entrada_modelo


def linha_exemplo(municipio):
    return pd.Series({
        "municipio": municipio, "mes": 8, "populacao": 13131,
        "taxa_lag_1": 10.0, "taxa_lag_2": 20.0, "taxa_lag_3": 30.0,
        "media_movel_3m": 20.0, "media_movel_6m": 25.0,
    })


def test_formatar_numero_padrao_brasileiro():
    assert formatar_numero(1234.5) == "1.234,50"
    assert formatar_numero(50.19) == "50,19"
    assert formatar_numero(0) == "0,00"
    assert formatar_numero(1234567.891, casas=1) == "1.234.567,9"


def test_nome_mes():
    assert nome_mes(1) == "Janeiro"
    assert nome_mes(8.0) == "Agosto"
    assert nome_mes(13) == "13"


def test_entrada_tem_colunas_na_ordem_do_treinamento(features):
    entrada = preparar_entrada_modelo(linha_exemplo("MANTENOPOLIS"), features)
    assert list(entrada.columns) == features
    assert entrada.shape == (1, 84)


def test_entrada_copia_variaveis_numericas(features):
    entrada = preparar_entrada_modelo(linha_exemplo("MANTENOPOLIS"), features)
    assert entrada.loc[0, "mes"] == 8
    assert entrada.loc[0, "populacao"] == 13131
    assert entrada.loc[0, "taxa_lag_3"] == 30.0
    assert entrada.loc[0, "media_movel_6m"] == 25.0


def test_entrada_marca_apenas_o_municipio_selecionado(features):
    entrada = preparar_entrada_modelo(linha_exemplo("MANTENOPOLIS"), features)
    colunas_municipio = [c for c in features if c.startswith("municipio_")]
    assert entrada.loc[0, "municipio_MANTENOPOLIS"] == 1.0
    assert entrada.loc[0, colunas_municipio].sum() == 1.0


def test_municipio_de_referencia_fica_com_todas_as_colunas_zeradas(features):
    # Afonso Cláudio foi a categoria descartada pelo drop_first=True no treinamento
    assert "municipio_AFONSO CLAUDIO" not in features
    entrada = preparar_entrada_modelo(linha_exemplo("AFONSO CLAUDIO"), features)
    colunas_municipio = [c for c in features if c.startswith("municipio_")]
    assert entrada.loc[0, colunas_municipio].sum() == 0.0

"""Funções de inferência e formatação usadas pela aplicação Streamlit."""

import pandas as pd

NOMES_MESES = {
    1: "Janeiro", 2: "Fevereiro", 3: "Março", 4: "Abril",
    5: "Maio", 6: "Junho", 7: "Julho", 8: "Agosto",
    9: "Setembro", 10: "Outubro", 11: "Novembro", 12: "Dezembro",
}

COLUNAS_NUMERICAS = [
    "mes",
    "populacao",
    "taxa_lag_1",
    "taxa_lag_2",
    "taxa_lag_3",
    "media_movel_3m",
    "media_movel_6m",
]


def preparar_entrada_modelo(linha, features_modelo):
    """Monta a linha de entrada do modelo na mesma ordem de colunas do treinamento.

    O município é representado por one-hot encoding. O primeiro município em
    ordem alfabética foi descartado no treinamento (drop_first=True) e fica
    representado por todas as colunas de município iguais a zero.
    """
    entrada = pd.DataFrame(0.0, index=[0], columns=features_modelo)

    for coluna in COLUNAS_NUMERICAS:
        if coluna in entrada.columns:
            entrada.loc[0, coluna] = linha[coluna]

    coluna_municipio = f"municipio_{linha['municipio']}"
    if coluna_municipio in entrada.columns:
        entrada.loc[0, coluna_municipio] = 1.0

    return entrada


def prever_linha(modelo, linha, features_modelo):
    """Retorna a taxa prevista (por 100 mil habitantes) para uma linha do painel."""
    entrada = preparar_entrada_modelo(linha, features_modelo)
    return float(modelo.predict(entrada)[0])


def formatar_numero(valor, casas=2):
    """Formata no padrão brasileiro: 1234.5 -> '1.234,50'."""
    return (
        f"{valor:,.{casas}f}"
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )


def nome_mes(numero):
    return NOMES_MESES.get(int(numero), str(numero))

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


def proximo_periodo(ano, mes):
    """Retorna (ano, mês) do mês seguinte."""
    return (ano + 1, 1) if mes == 12 else (ano, mes + 1)


def montar_entradas_proximo_mes(painel):
    """Monta, para cada município, as características do mês seguinte ao último período do painel.

    Acrescenta ao painel uma linha por município para o mês seguinte (com a taxa
    ainda desconhecida) e recalcula os lags e médias móveis com a mesma função
    usada no pipeline, garantindo as mesmas regras do treinamento. Como a
    estimativa populacional do ano seguinte ainda não está disponível, é usada
    a população mais recente de cada município.
    """
    from src.pipeline import criar_features

    base = painel[["municipio", "ano", "mes", "populacao", "taxa_100k_total"]]
    base = base.sort_values(["municipio", "ano", "mes"])
    ultimo = base[["ano", "mes"]].drop_duplicates().sort_values(["ano", "mes"]).iloc[-1]
    ano, mes = proximo_periodo(int(ultimo["ano"]), int(ultimo["mes"]))

    novas = base.groupby("municipio", as_index=False).last()[["municipio", "populacao"]]
    novas["ano"] = ano
    novas["mes"] = mes
    novas["taxa_100k_total"] = float("nan")

    completo = criar_features(pd.concat([base, novas], ignore_index=True))
    entradas = completo[(completo["ano"] == ano) & (completo["mes"] == mes)]
    entradas = entradas.dropna(subset=["taxa_lag_3", "media_movel_6m"])
    return entradas.drop(columns="taxa_100k_total").reset_index(drop=True)


def prever_proximo_mes(modelo, painel, features_modelo):
    """Retorna as entradas do mês seguinte com a coluna 'taxa_prevista'."""
    entradas = montar_entradas_proximo_mes(painel)
    entradas["taxa_prevista"] = [
        prever_linha(modelo, linha, features_modelo) for _, linha in entradas.iterrows()
    ]
    return entradas

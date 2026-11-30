"""Pipeline de preparação dos dados.

Reproduz, em funções reutilizáveis, os Passos 1 a 4 do notebook
(unificação, grade espaço-temporal, integração populacional e
engenharia de características). É usado pelos testes para verificar
que a base processada versionada no repositório corresponde ao
resultado do pipeline.
"""

from pathlib import Path
import unicodedata

import pandas as pd

ANOS = [2023, 2024, 2025]

COLUNAS_TEMPORAIS = [
    "taxa_lag_1",
    "taxa_lag_2",
    "taxa_lag_3",
    "media_movel_3m",
    "media_movel_6m",
]


def normalizar_municipio(valor):
    """Remove espaços nas extremidades, converte para maiúsculas e remove acentos."""
    valor = str(valor).strip().upper()
    valor = unicodedata.normalize("NFKD", valor)
    return "".join(c for c in valor if not unicodedata.combining(c))


def carregar_bases(raiz):
    """Carrega as bases processadas da SESP/ES (2023-2024 e 2025) e do IBGE."""
    raiz = Path(raiz)
    pasta_fraude = raiz / "data" / "processed" / "sesp-es" / "estelionato-fraude"
    pasta_pop = raiz / "data" / "processed" / "ibge" / "populacao"

    fraude_geral = pd.read_csv(pasta_fraude / "estelionato-e-fraude-es-clean.csv", encoding="latin1", sep=";")
    fraude_2025 = pd.read_csv(pasta_fraude / "estelionato-e-fraude-2025-es-clean.csv", encoding="latin1", sep=";")
    populacao = pd.read_csv(pasta_pop / "populacao-es-clean.csv", encoding="latin1", sep=";", thousands=".")
    return fraude_geral, fraude_2025, populacao


def unificar_ocorrencias(fraude_geral, fraude_2025):
    """Passo 1: une as bases e padroniza os nomes. Registros repetidos são mantidos."""
    df = pd.concat([fraude_geral, fraude_2025], ignore_index=True)
    df = df.rename(columns={"mes ": "mes"})
    df["municipio"] = df["municipio"].apply(normalizar_municipio)
    return df


def construir_grade(ocorrencias, municipios, anos=ANOS):
    """Passo 2: agrega por município e mês e completa a grade com zeros."""
    mensal = (
        ocorrencias.groupby(["ano", "mes", "municipio"], as_index=False)
        .agg(total_ocorrencias=("municipio", "size"), ocorrencias_web=("ambiente_web", "sum"))
    )
    grade = pd.MultiIndex.from_product(
        [anos, range(1, 13), sorted(municipios)], names=["ano", "mes", "municipio"]
    ).to_frame(index=False)

    grade = grade.merge(mensal, on=["ano", "mes", "municipio"], how="left")
    cols = ["total_ocorrencias", "ocorrencias_web"]
    grade[cols] = grade[cols].fillna(0).astype(int)
    return grade.sort_values(["municipio", "ano", "mes"]).reset_index(drop=True)


def integrar_populacao(grade, populacao):
    """Passo 3: associa a população anual e calcula as taxas por 100 mil habitantes."""
    populacao = populacao.copy()
    populacao["municipio"] = populacao["municipio"].apply(normalizar_municipio)
    df = grade.merge(populacao[["municipio", "ano", "populacao"]], on=["municipio", "ano"], how="left")
    df["taxa_100k_total"] = (df["total_ocorrencias"] / df["populacao"] * 100000).round(2)
    df["taxa_100k_web"] = (df["ocorrencias_web"] / df["populacao"] * 100000).round(2)
    return df


def criar_features(df):
    """Passo 4: lags e médias móveis calculados apenas com meses anteriores."""
    df = df.sort_values(["municipio", "ano", "mes"]).reset_index(drop=True)
    grupo = df.groupby("municipio")["taxa_100k_total"]
    for k in (1, 2, 3):
        df[f"taxa_lag_{k}"] = grupo.shift(k)

    lag1 = df.groupby("municipio")["taxa_lag_1"]
    df["media_movel_3m"] = lag1.transform(lambda x: x.rolling(3, min_periods=3).mean())
    df["media_movel_6m"] = lag1.transform(lambda x: x.rolling(6, min_periods=6).mean())
    df[COLUNAS_TEMPORAIS] = df[COLUNAS_TEMPORAIS].round(2)
    return df


def gerar_painel(raiz):
    """Executa os Passos 1 a 4 e retorna o painel município-mês."""
    fraude_geral, fraude_2025, populacao = carregar_bases(raiz)
    ocorrencias = unificar_ocorrencias(fraude_geral, fraude_2025)
    municipios = populacao["municipio"].apply(normalizar_municipio).dropna().unique()
    grade = construir_grade(ocorrencias, municipios)
    return criar_features(integrar_populacao(grade, populacao))

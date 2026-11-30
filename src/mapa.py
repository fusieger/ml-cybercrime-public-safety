"""Preparação dos dados do mapa coroplético dos municípios do Espírito Santo.

A malha municipal vem da API de malhas do IBGE (GeoJSON), cujas feições
são identificadas pelo código de 7 dígitos do município ("codarea").
O código é associado ao nome do município pela base populacional do IBGE
usada no projeto, que traz os 5 dígitos finais do código.
"""

import json

import pandas as pd

from src.pipeline import normalizar_municipio

CODIGO_UF_ES = "32"

# Escala sequencial azul (5 classes, do menor para o maior valor)
CORES_CLASSES = ["#cce3fd", "#84b9f3", "#338ced", "#1b64be", "#0e3d7e"]


def hex_para_rgb(cor):
    cor = cor.lstrip("#")
    return [int(cor[i:i + 2], 16) for i in (0, 2, 4)]


def carregar_codigos_municipios(caminho_populacao):
    """Retorna {código IBGE de 7 dígitos: nome normalizado do município}."""
    pop = pd.read_csv(caminho_populacao, sep=";", encoding="latin1", dtype={"codigo_ibge": str})
    pop = pop.drop_duplicates("codigo_ibge")
    return {
        CODIGO_UF_ES + codigo.zfill(5): normalizar_municipio(nome)
        for codigo, nome in zip(pop["codigo_ibge"], pop["municipio"])
    }


def _codigo_da_feicao(propriedades):
    for chave in ("codarea", "CD_MUN", "cod_ibge", "id"):
        if chave in propriedades:
            return str(propriedades[chave])
    return None


def extrair_poligonos(geojson, codigos):
    """Converte o GeoJSON em uma tabela com um polígono por linha.

    Multipolígonos são separados em vários polígonos do mesmo município.
    """
    linhas = []
    for feicao in geojson["features"]:
        codigo = _codigo_da_feicao(feicao.get("properties", {}))
        municipio = codigos.get(codigo)
        if municipio is None:
            continue
        geometria = feicao["geometry"]
        if geometria["type"] == "Polygon":
            poligonos = [geometria["coordinates"]]
        elif geometria["type"] == "MultiPolygon":
            poligonos = geometria["coordinates"]
        else:
            continue
        for aneis in poligonos:
            linhas.append({"municipio": municipio, "poligono": aneis})
    return pd.DataFrame(linhas)


def carregar_poligonos(caminho_geojson, caminho_populacao):
    with open(caminho_geojson, encoding="utf-8") as arquivo:
        geojson = json.load(arquivo)
    return extrair_poligonos(geojson, carregar_codigos_municipios(caminho_populacao))


def classificar_quintis(valores):
    """Divide os valores em 5 classes de mesma quantidade (quintis). Retorna classes e limites."""
    classes, limites = pd.qcut(valores, 5, labels=False, retbins=True, duplicates="drop")
    return classes.astype(int), limites


def montar_dados_mapa(poligonos, valores, formatar):
    """Associa a cada polígono o valor do município, a classe e a cor.

    poligonos: DataFrame de extrair_poligonos
    valores: Series indexada pelo nome normalizado do município
    formatar: função que converte o valor em texto para o tooltip
    """
    classes, limites = classificar_quintis(valores)
    tabela = pd.DataFrame({
        "municipio": valores.index,
        "valor": valores.to_numpy(),
        "classe": classes.to_numpy(),
    })
    tabela["valor_formatado"] = tabela["valor"].map(formatar)
    tabela["cor"] = tabela["classe"].map(lambda c: hex_para_rgb(CORES_CLASSES[c]))
    dados = poligonos.merge(tabela, on="municipio", how="inner")
    return dados, limites

"""Testes da preparação do mapa coroplético (src/mapa.py)."""

import pandas as pd
import pytest

from src.mapa import (
    CORES_CLASSES,
    carregar_codigos_municipios,
    carregar_poligonos,
    extrair_poligonos,
    hex_para_rgb,
    montar_dados_mapa,
)

QUADRADO = [[[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]]]


def geojson_exemplo():
    return {
        "type": "FeatureCollection",
        "features": [
            {"type": "Feature", "properties": {"codarea": "3200102"},
             "geometry": {"type": "Polygon", "coordinates": QUADRADO}},
            {"type": "Feature", "properties": {"codarea": "3205309"},
             "geometry": {"type": "MultiPolygon", "coordinates": [QUADRADO, QUADRADO]}},
            {"type": "Feature", "properties": {"codarea": "9999999"},
             "geometry": {"type": "Polygon", "coordinates": QUADRADO}},
        ],
    }


def test_hex_para_rgb():
    assert hex_para_rgb("#ffffff") == [255, 255, 255]
    assert hex_para_rgb("#0e3d7e") == [14, 61, 126]


def test_codigos_ibge_de_7_digitos(raiz):
    codigos = carregar_codigos_municipios(raiz / "data/processed/ibge/populacao/populacao-es-clean.csv")
    assert len(codigos) == 78
    assert codigos["3200102"] == "AFONSO CLAUDIO"
    assert codigos["3205309"] == "VITORIA"


def test_extrair_poligonos_separa_multipoligonos_e_ignora_codigos_desconhecidos():
    codigos = {"3200102": "AFONSO CLAUDIO", "3205309": "VITORIA"}
    poligonos = extrair_poligonos(geojson_exemplo(), codigos)
    assert poligonos["municipio"].value_counts().to_dict() == {"VITORIA": 2, "AFONSO CLAUDIO": 1}


def test_dados_do_mapa_usam_5_classes_do_menor_para_o_maior():
    poligonos = pd.DataFrame({"municipio": list("ABCDEFGHIJ"), "poligono": [QUADRADO] * 10})
    valores = pd.Series(range(10), index=list("ABCDEFGHIJ"), dtype=float)
    dados, limites = montar_dados_mapa(poligonos, valores, str)

    assert len(limites) == 6
    assert dados.set_index("municipio").loc["A", "cor"] == hex_para_rgb(CORES_CLASSES[0])
    assert dados.set_index("municipio").loc["J", "cor"] == hex_para_rgb(CORES_CLASSES[-1])
    assert dados["classe"].value_counts().tolist() == [2, 2, 2, 2, 2]


def test_malha_do_ibge_cobre_os_78_municipios(raiz):
    caminho = raiz / "data" / "geo" / "municipios-es.json"
    if not caminho.exists():
        pytest.skip("malha municipal ainda não adicionada ao repositório")
    poligonos = carregar_poligonos(caminho, raiz / "data/processed/ibge/populacao/populacao-es-clean.csv")
    assert poligonos["municipio"].nunique() == 78

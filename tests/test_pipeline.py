"""Testes do pipeline de dados (src/pipeline.py) e da base processada versionada."""

import pandas as pd
import pytest

from src.pipeline import construir_grade, criar_features, gerar_painel, normalizar_municipio


# ---------- Unitários ----------

def test_normalizar_municipio():
    assert normalizar_municipio("  Vitória ") == "VITORIA"
    assert normalizar_municipio("São Mateus") == "SAO MATEUS"
    assert normalizar_municipio("Águia Branca") == "AGUIA BRANCA"


def test_grade_preenche_meses_sem_ocorrencia_com_zero():
    ocorrencias = pd.DataFrame({
        "ano": [2023, 2023, 2023],
        "mes": [1, 1, 3],
        "municipio": ["A", "A", "B"],
        "ambiente_web": [1, 0, 1],
    })
    grade = construir_grade(ocorrencias, ["A", "B"], anos=[2023])

    assert len(grade) == 2 * 12
    assert grade["total_ocorrencias"].sum() == 3
    a_jan = grade.query("municipio == 'A' and mes == 1").iloc[0]
    assert (a_jan["total_ocorrencias"], a_jan["ocorrencias_web"]) == (2, 1)
    assert grade.query("municipio == 'A' and mes == 2")["total_ocorrencias"].item() == 0


def test_features_usam_apenas_meses_anteriores():
    taxas = [10.0, 20.0, 30.0, 40.0, 50.0, 60.0, 70.0]
    df = pd.DataFrame({
        "municipio": ["A"] * 7, "ano": [2023] * 7, "mes": range(1, 8),
        "taxa_100k_total": taxas,
    })
    df = criar_features(df)

    julho = df.iloc[6]  # taxa do mês = 70
    assert julho["taxa_lag_1"] == 60.0
    assert julho["taxa_lag_3"] == 40.0
    assert julho["media_movel_3m"] == pytest.approx((40 + 50 + 60) / 3)
    assert julho["media_movel_6m"] == pytest.approx(sum(taxas[:6]) / 6)
    # o primeiro mês não tem histórico
    assert df.iloc[0][["taxa_lag_1", "media_movel_3m"]].isna().all()
    # a média de 6 meses só existe com histórico completo
    assert df["media_movel_6m"].notna().sum() == 1


# ---------- Integração: base versionada ----------

def test_painel_tem_grade_completa(painel):
    assert painel.shape == (78 * 36, 13)
    assert painel["municipio"].nunique() == 78
    assert not painel.duplicated(["municipio", "ano", "mes"]).any()


def test_painel_preserva_total_de_ocorrencias(painel):
    assert painel["total_ocorrencias"].sum() == 141743


def test_nulos_apenas_por_falta_de_historico(painel):
    esperados = {"taxa_lag_1": 78, "taxa_lag_2": 156, "taxa_lag_3": 234,
                 "media_movel_3m": 234, "media_movel_6m": 468}
    assert painel[list(esperados)].isna().sum().to_dict() == esperados
    outras = painel.drop(columns=list(esperados))
    assert outras.notna().all().all()


def test_taxa_por_100_mil(painel):
    calculada = (painel["total_ocorrencias"] / painel["populacao"] * 100000).round(2)
    pd.testing.assert_series_equal(calculada, painel["taxa_100k_total"], check_names=False)


def test_pipeline_reproduz_base_versionada(raiz, painel):
    gerado = gerar_painel(raiz)
    pd.testing.assert_frame_equal(gerado, painel, check_dtype=False)

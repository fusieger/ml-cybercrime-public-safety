"""Testes de aceite da aplicação Streamlit, executada sem navegador (AppTest)."""

from pathlib import Path

import pytest

pytest.importorskip("streamlit")
from streamlit.testing.v1 import AppTest  # noqa: E402

APP = str(Path(__file__).resolve().parent.parent / "app" / "streamlit_app.py")


@pytest.fixture(scope="module")
def app():
    at = AppTest.from_file(APP, default_timeout=120)
    at.run()
    return at


def metricas(at):
    return {m.label: m.value for m in at.metric}


def test_app_inicia_sem_erros(app):
    assert not app.exception
    assert len(app.tabs) == 4


def test_visao_geral_mostra_indicadores(app):
    valores = metricas(app)
    assert valores["Ocorrências"] == "141.743"
    assert valores["Municípios"] == "78"


def test_consulta_de_predicao_mantenopolis_agosto(app):
    # Critério de aceite (US04): exibir previsão, valor observado e erro
    app.selectbox(key="municipio_predicao").select("MANTENOPOLIS").run()
    app.selectbox(key="mes_predicao").select(8).run()
    assert not app.exception

    valores = metricas(app)
    assert valores["Taxa prevista / 100 mil"] == "50,19"
    assert valores["Taxa observada / 100 mil"] == "327,47"
    assert valores["Diferença absoluta"] == "277,28"


def test_previsao_do_proximo_mes_mantenopolis(app):
    # Critério de aceite (US03): estimativa para o mês seguinte ao último período
    app.selectbox(key="municipio_proximo_mes").select("MANTENOPOLIS").run()
    assert not app.exception

    valores = metricas(app)
    assert valores["Taxa prevista (janeiro/2026)"] == "91,74"
    assert valores["Taxa do último mês observado"] == "76,16"

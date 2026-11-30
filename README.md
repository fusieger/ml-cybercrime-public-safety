# Predição Espaço-Temporal de Estelionatos e Fraudes

Projeto acadêmico desenvolvido na disciplina de Planejamento e Gestão de Projetos da Universidade Federal da Fronteira Sul (UFFS).

[![Testes](https://github.com/fusieger/ml-cybercrime-public-safety/actions/workflows/testes.yml/badge.svg)](https://github.com/fusieger/ml-cybercrime-public-safety/actions/workflows/testes.yml)
[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/fusieger/ml-cybercrime-public-safety/blob/main/notebooks/Predi%C3%A7%C3%A3o_Espa%C3%A7o_Temporal_de_Estelionatos_e_Fraudes_um_Estudo_de_Caso_no_Esp%C3%ADrito_Santo.ipynb)

**Aplicação:** https://ml-cybercrime-public-safety-sf6t6tjf3moh4dn7xrn2f3.streamlit.app/

O projeto investiga a utilização de técnicas de Machine Learning para estimar mensalmente a taxa de ocorrências de estelionato e fraude por 100 mil habitantes nos municípios do Espírito Santo.

## Problema

O crescimento dos registros de estelionato e fraude, especialmente aqueles associados a meios digitais, cria novos desafios para análise e acompanhamento da segurança pública.

Além do número absoluto de ocorrências, é necessário considerar diferenças populacionais entre municípios e a evolução temporal dos registros.

O projeto busca responder à seguinte questão:

> Como técnicas de Machine Learning podem ser utilizadas para estimar mensalmente a taxa de ocorrências de estelionato e fraude nos municípios do Espírito Santo a partir do histórico das ocorrências e da população municipal?

## Objetivo

Desenvolver e avaliar uma abordagem baseada em Machine Learning capaz de identificar padrões espaço-temporais e estimar mensalmente a taxa de ocorrências de estelionato e fraude nos municípios do Espírito Santo, utilizando registros públicos de segurança e dados populacionais.

## Fontes de Dados

O projeto utiliza duas fontes públicas principais:

### SESP/ES

Secretaria de Estado da Segurança Pública e Defesa Social do Espírito Santo.

Base utilizada:

- Estelionato e Fraude;
- registros entre 2023 e 2025;
- granularidade municipal e temporal;
- identificação de ocorrências associadas ao ambiente Web.

### IBGE

Instituto Brasileiro de Geografia e Estatística.

Dados utilizados:

- estimativas anuais de população municipal (2023, 2024 e 2025), usadas para calcular taxas mensais por 100 mil habitantes;
- malha municipal do Espírito Santo, usada nos mapas da aplicação.

Detalhes, arquivos e datas de acesso estão em [`data/README.md`](data/README.md).

## Pipeline de Dados

O fluxo principal do projeto é:

```text
Dados SESP/ES + IBGE
        ↓
Preparação e padronização
        ↓
Grade espaço-temporal
        ↓
Integração populacional
        ↓
Engenharia de características
        ↓
Treinamento dos modelos
        ↓
Avaliação temporal
        ↓
Seleção do Random Forest
        ↓
Exportação dos artefatos
        ↓
Aplicação Streamlit
```

A base processada contém todas as combinações entre os 78 municípios do Espírito Santo e os 36 meses analisados entre 2023 e 2025, totalizando 2.808 observações município-mês.

## Engenharia de Características

Foram utilizadas características temporais construídas apenas com informações anteriores ao período analisado:

- mês do ano;
- população;
- taxa do mês anterior;
- taxa de dois meses anteriores;
- taxa de três meses anteriores;
- média móvel de três meses;
- média móvel de seis meses;
- município.

Essa estratégia evita vazamento de informações futuras durante o treinamento.

## Modelos Avaliados

Foram comparadas cinco abordagens:

- baseline de persistência, utilizando a taxa do mês anterior;
- baseline de média móvel dos três meses anteriores;
- baseline de média móvel dos seis meses anteriores;
- Random Forest Regressor;
- XGBoost Regressor.

O treinamento usa o período de julho de 2023 a dezembro de 2024 (1.404 observações), pois os seis primeiros meses não têm histórico para a média móvel de seis meses. Os 12 meses de 2025 (936 observações) foram reservados para teste. Os modelos usam os hiperparâmetros padrão das bibliotecas (100 árvores, `random_state=42`).

## Resultados

| Modelo | MAE | RMSE | R² |
|---|---:|---:|---:|
| Baseline de persistência (mês anterior) | 23,28 | 32,21 | 0,2735 |
| Baseline de média móvel (3 meses) | 20,88 | 29,22 | 0,4024 |
| Baseline de média móvel (6 meses) | 20,51 | 28,55 | 0,4292 |
| Random Forest | **20,21** | **27,96** | **0,4527** |
| XGBoost | 21,54 | 29,45 | 0,3930 |

O Random Forest apresentou o melhor desempenho nas três métricas e foi selecionado para o MVP. Ele reduziu o MAE em 13,2% em relação à persistência, mas apenas 1,4% em relação à média móvel de seis meses, que é também a característica mais importante do modelo (52,4% da importância). A maior parte da informação preditiva está, portanto, no nível médio recente de cada município.

O erro é maior nos municípios pequenos (MAE de 22,64 e 25,09 nos dois quartis de menor população, contra 14,52 no de maior população), onde poucas ocorrências alteram muito a taxa.

Os valores previstos representam taxas mensais estimadas por 100 mil habitantes e não devem ser interpretados como probabilidade individual de vitimização.

## MVP

A aplicação interativa foi desenvolvida com Streamlit e publicada no Streamlit Community Cloud.

### Acessar o MVP

https://ml-cybercrime-public-safety-sf6t6tjf3moh4dn7xrn2f3.streamlit.app/

A aplicação possui quatro áreas principais:

### Visão Geral

Permite visualizar:

- número total de ocorrências;
- quantidade de municípios analisados;
- taxa média por 100 mil habitantes;
- proporção de ocorrências associadas ao ambiente Web;
- evolução mensal das ocorrências;
- média móvel de três meses;
- ranking de taxas médias por município;
- mapa da taxa média por município (2023 a 2025).

### Análise por Município

Permite selecionar um município e consultar:

- total de ocorrências;
- taxa média;
- taxa máxima;
- evolução da taxa mensal;
- ocorrências associadas ao ambiente Web;
- média móvel de três meses;
- histórico mensal.

### Predições

Permite selecionar um município e um mês de 2025 e consultar:

- taxa prevista;
- taxa observada;
- diferença absoluta;
- características históricas utilizadas pelo modelo;
- ranking de taxa prevista entre os municípios.

### Previsão janeiro/2026

Apresenta a estimativa para o mês seguinte ao último período da base, calculada com as mesmas regras do treinamento:

- taxa prevista para cada município;
- taxa do último mês observado e média dos últimos seis meses;
- mapa da taxa prevista;
- ranking dos municípios com maiores taxas previstas.

Como a estimativa populacional de 2026 ainda não foi publicada, é usada a população de 2025.

## Sprint 4 — Evolução

Durante a Sprint 4, o MVP foi submetido a uma avaliação exploratória com cinco participantes.

Os participantes avaliaram a aplicação por meio de questões em escala de 1 a 5 e perguntas abertas.

Os principais resultados foram:

| Critério | Média |
|---|---:|
| Clareza da finalidade da aplicação | 4,4 |
| Facilidade para localizar análise por município | 4,8 |
| Clareza da taxa por 100 mil habitantes | 4,0 |
| Clareza entre taxa prevista e observada | 4,2 |
| Contribuição dos gráficos para compreensão | 5,0 |
| Navegação entre as seções | 5,0 |

A avaliação indicou que os principais pontos de melhoria estavam relacionados à explicabilidade dos indicadores e das previsões.

Com base no feedback recebido, foram implementadas as seguintes melhorias:

- inclusão de explicações adicionais para os principais indicadores;
- contextualização do conceito de ocorrência;
- explicação da taxa por 100 mil habitantes;
- explicação das ocorrências associadas ao ambiente Web;
- maior clareza na diferença entre taxa prevista e observada;
- explicação da diferença absoluta;
- inclusão de média móvel de três meses nas visualizações temporais;
- apresentação dos meses por nome na área de predições;
- revisão de textos da interface para reduzir interpretações equivocadas.

A avaliação possui caráter exploratório, pois foi realizada com uma amostra reduzida de cinco participantes selecionados por conveniência. O detalhamento está em [`docs/validacao-mvp.md`](docs/validacao-mvp.md).

## Sprint 5 — Consolidação

- Notebook executado do início ao fim com as saídas salvas e versões das bibliotecas fixadas (scikit-learn 1.6.1).
- Inclusão de baselines de média móvel, importância das características e erro por porte populacional na avaliação.
- Previsão do mês seguinte (janeiro/2026) e mapas coropléticos na aplicação.
- Pipeline de dados e funções da aplicação organizados em `src/`.
- Testes automatizados (unitários, de integração e de aceite) executados pelo GitHub Actions.
- Revisão do Business Model Canvas, do backlog e da documentação.

## Testes

```bash
pip install -r requirements-dev.txt
pytest
```

| Tipo | O que verifica |
|---|---|
| Unitários | formatação dos indicadores, entrada do modelo (84 características na ordem do treinamento), construção dos lags e médias móveis sem vazamento, preparação do mapa |
| Integração | integridade do painel (2.808 observações, 141.743 ocorrências), pipeline reproduz a base versionada, modelo reproduz as métricas do artigo e supera os baselines, malha cobre os 78 municípios |
| Aceite | a aplicação abre sem erros, exibe previsão, valor observado e erro para um caso conhecido (US04) e a previsão do mês seguinte (US03) |

Os testes rodam automaticamente a cada atualização do repositório (aba Actions).

## Como reproduzir

1. **Ambiente.** Python 3.13 e as dependências fixadas:

   ```bash
   git clone https://github.com/fusieger/ml-cybercrime-public-safety.git
   cd ml-cybercrime-public-safety
   python -m venv .venv
   source .venv/bin/activate        # Windows: .venv\Scripts\activate
   pip install -r requirements-dev.txt
   ```

2. **Notebook.** Abra pelo botão "Abrir no Colab" acima e use *Ambiente de execução → Executar tudo*. O notebook clona o repositório, instala o scikit-learn 1.6.1 e regenera a base processada, o modelo e a lista de características. O Random Forest deve reproduzir MAE 20,21, RMSE 27,96 e R² 0,4527. Também pode ser executado localmente, a partir da pasta `notebooks/`.

3. **Testes.** `pytest` confirma que os artefatos versionados correspondem ao pipeline e às métricas do artigo.

4. **Aplicação.** `streamlit run app/streamlit_app.py`

5. **Figuras do artigo.** `python src/gerar_figuras.py` gera as figuras em `article/figuras/`.

## Estrutura do Repositório

```text
ml-cybercrime-public-safety/
├── .github/
│   ├── workflows/testes.yml       testes automáticos (GitHub Actions)
│   ├── ISSUE_TEMPLATE/            modelos de issue (tarefa e bug)
│   └── pull_request_template.md
├── app/
│   └── streamlit_app.py           aplicação Streamlit
├── article/                       artigo (edição no Overleaf)
├── data/
│   ├── raw/                       dados originais (SESP/ES e IBGE)
│   ├── processed/                 dados limpos e painel de modelagem
│   └── geo/                       malha municipal do ES (GeoJSON)
├── docs/                          canvas, backlog, casos de uso, validação, referências
├── models/
│   ├── random_forest.joblib
│   └── features_modelo.json
├── notebooks/                     pipeline completo (Colab)
├── src/
│   ├── pipeline.py                preparação dos dados (Passos 1 a 4 do notebook)
│   ├── predicao.py                inferência e previsão do mês seguinte
│   ├── mapa.py                    preparação dos mapas
│   └── gerar_figuras.py           figuras do artigo
├── tests/                         testes unitários, de integração e de aceite
├── pytest.ini
├── requirements.txt
└── requirements-dev.txt
```

## Documentação

- [Business Model Canvas](docs/canvas.md)
- [Backlog de requisitos](docs/backlog-requisitos.md)
- [Casos de uso](docs/use-cases.md)
- [Validação do MVP](docs/validacao-mvp.md)
- [Referências e leituras](docs/artigos.md)
- [Dados](data/README.md)

## Artefatos do Modelo

Os principais artefatos utilizados pelo MVP são:

```text
data/processed/modelagem/painel_municipal_mensal.csv
models/random_forest.joblib
models/features_modelo.json
```

O modelo é carregado diretamente pela aplicação Streamlit, evitando a necessidade de novo treinamento a cada execução.

## Tecnologias

- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Joblib
- Streamlit e pydeck (mapas)
- Matplotlib e Seaborn
- pytest
- Google Colab
- GitHub e GitHub Actions
- Streamlit Community Cloud

## Limitações

Entre as principais limitações do projeto estão:

- série histórica limitada ao período entre 2023 e 2025;
- análise restrita ao estado do Espírito Santo;
- ausência de identificador único das ocorrências;
- utilização de população anual em séries mensais;
- município de registro do boletim não necessariamente corresponde ao local de atuação do autor;
- ausência de variáveis socioeconômicas e outros fatores externos;
- maior dificuldade do modelo para antecipar mudanças abruptas nas taxas, sobretudo em municípios pequenos;
- ganho pequeno do Random Forest em relação a uma média móvel simples, avaliado com uma única divisão temporal e hiperparâmetros padrão;
- validação do MVP realizada com uma amostra reduzida de participantes.

## Repositório e Aplicação

Repositório:

https://github.com/fusieger/ml-cybercrime-public-safety

Aplicação:

https://ml-cybercrime-public-safety-sf6t6tjf3moh4dn7xrn2f3.streamlit.app/

## Autores

Gabriel Henrique Menoncin  
Guilherme Fusieger

Universidade Federal da Fronteira Sul — UFFS  
Campus Chapecó

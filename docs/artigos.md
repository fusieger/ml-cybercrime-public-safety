# Referências e Leituras do Projeto

Este documento reúne os principais trabalhos acadêmicos e materiais consultados durante o desenvolvimento do projeto.

## Trabalhos citados no artigo

### 1. ARAÚJO JÚNIOR, Adelson Dias de. Predspot: Predicting Crime Hotspots with Machine Learning

Dissertação de mestrado desenvolvida na Universidade Federal do Rio Grande do Norte (UFRN), com foco na previsão de hotspots criminais utilizando características espaço-temporais e técnicas de aprendizado de máquina.

**Relação com o projeto:**  
O trabalho apresenta forte aderência metodológica à proposta desta pesquisa, especialmente pelo uso de regressão, características temporais, tendência, sazonalidade, comparação com baseline e análise espaço-temporal de ocorrências criminais.

- [Dissertação no Repositório da UFRN](https://repositorio.ufrn.br/items/8fc98934-67e1-46f6-990e-8ef36877eb9f)
- [Código-fonte / implementação](https://github.com/adaj/predspot)

---

### 2. HOSSAIN, Sohrab et al. Crime Prediction Using Spatio-Temporal Data

Trabalho publicado em 2020 que utiliza dados criminais históricos de San Francisco para aplicação de técnicas de aprendizado supervisionado na predição de atividades criminais.

**Relação com o projeto:**  
Contribui para a fundamentação da utilização conjunta de informações espaciais, temporais e técnicas de Machine Learning na análise de registros criminais.

- [Publicação (Springer)](https://doi.org/10.1007/978-981-15-6648-6_22)
- DOI: https://doi.org/10.1007/978-981-15-6648-6_22

---

### 3. DU, Yingjie; DING, Ning. A Systematic Review of Multi-Scale Spatio-Temporal Crime Prediction Methods

Revisão sistemática publicada em 2023 sobre métodos utilizados para predição espaço-temporal de criminalidade em diferentes escalas espaciais e temporais.

**Relação com o projeto:**  
Fornece uma visão geral do estado da arte da área e permite posicionar metodologicamente esta pesquisa entre diferentes estratégias de previsão criminal.

- [Artigo no MDPI](https://www.mdpi.com/2220-9964/12/6/209)
- DOI: https://doi.org/10.3390/ijgi12060209

---

### 4. PEFFERS, Ken et al. A Design Science Research Methodology for Information Systems Research

Artigo publicado em 2007 no Journal of Management Information Systems que propõe a metodologia Design Science Research (DSR) para pesquisas que constroem e avaliam artefatos.

**Relação com o projeto:**
Fundamenta a metodologia do trabalho, que desenvolve e avalia um artefato (o pipeline e a aplicação) em ciclos de desenvolvimento.

- DOI: https://doi.org/10.2753/MIS0742-1222240302

---

### 5. STUDER, Stefan et al. Towards CRISP-ML(Q): A Machine Learning Process Model with Quality Assurance Methodology

Artigo publicado em 2021 na revista Machine Learning and Knowledge Extraction que propõe um modelo de processo para projetos de Machine Learning com garantia de qualidade.

**Relação com o projeto:**
Orienta a organização das fases de entendimento do problema, preparação dos dados, modelagem, avaliação e implantação, relacionadas às sprints do projeto.

- DOI: https://doi.org/10.3390/make3020020

---

## Fontes de dados e documentos institucionais

### Secretaria de Estado da Segurança Pública e Defesa Social do Espírito Santo

Base pública de ocorrências de Estelionato/Fraude utilizada como principal fonte de dados criminais do projeto.

- [Dataset Estelionato e Fraude](https://dados.es.gov.br/dataset/estelionato-fraude)

### Instituto Brasileiro de Geografia e Estatística — IBGE

Estimativas populacionais municipais utilizadas para cálculo das taxas de ocorrências por 100 mil habitantes.

- [IBGE — Estatísticas Sociais: População](https://www.ibge.gov.br/estatisticas/sociais/populacao)
- [API de Malhas Geográficas (malha municipal usada nos mapas)](https://servicodados.ibge.gov.br/api/docs/malhas?versao=3)

### Fórum Brasileiro de Segurança Pública — FBSP

Anuário Brasileiro de Segurança Pública 2026, utilizado para contextualizar o crescimento dos crimes de estelionato no país.

- [Anuário Brasileiro de Segurança Pública 2026](https://publicacoes.forumseguranca.org.br/handle/fbsp/305)

---

## Leituras complementares

Os trabalhos abaixo foram consultados durante a definição do problema e da metodologia, mas não são atualmente citados no artigo científico.

### Predição criminal e policiamento preditivo

- **STEval: A Framework for Evaluating Spatio-Temporal Crime Prediction Models**
  - Material relacionado à avaliação de modelos de predição espaço-temporal.

- **Policiamento Preditivo e Inteligência Artificial: Análise de Desempenho do Algoritmo Random Forest na Predição de Ocorrências**
  - Aplicação de Random Forest em problemas de predição criminal.

### Fraude e aprendizado de máquina

- **Martins, Emerson; Glegale, Napoleão Verardi. Detecção de fraudes no segmento de crédito financeiro utilizando aprendizado de máquina: uma revisão da literatura**
  - Revisão sobre técnicas de Machine Learning aplicadas à detecção de fraudes financeiras.
  - DOI: https://doi.org/10.18624/etech.v15i3.1198

- **Inteligência Artificial na Gestão da Investigação Criminal**
  - Material complementar relacionado à utilização de Inteligência Artificial no contexto de investigação criminal.

### Outros métodos de predição espaço-temporal

- **Crime Forecasting: A Spatio-temporal Analysis with Deep Learning Models**
  - Trabalho com abordagem baseada em Deep Learning e CNN-LSTM.

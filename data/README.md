# Dados

Este diretório contém os conjuntos de dados utilizados no projeto "Predição Espaço-Temporal de Estelionatos e Fraudes: um Estudo de Caso no Espírito Santo".

## Justificativa da escolha dos datasets

**SESP/ES:** fornece dados oficiais de ocorrências de estelionato e fraude em nível municipal, com informação temporal suficiente para análises espaço-temporais e compatibilidade direta com o problema de pesquisa.

**IBGE:** é a fonte oficial de população municipal brasileira, permitindo normalizar as ocorrências absolutas e calcular taxas por 100 mil habitantes, reduzindo distorções causadas pelas diferenças populacionais entre municípios. O IBGE também fornece a malha municipal usada nos mapas da aplicação.

Outros datasets avaliados possuíam granularidade insuficiente, ausência de dados municipais ou incompatibilidade temporal.

## Estrutura

```text
data/
├── raw/          dados originais das fontes oficiais, sem alterações
├── processed/    dados limpos, integrados e o painel de modelagem (ver processed/README.md)
└── geo/          malha municipal do Espírito Santo (GeoJSON)
```

Os arquivos de `raw/` não devem ser modificados diretamente. As fontes e datas de acesso de cada arquivo estão nos arquivos `SOURCES` de cada pasta.

---

## SESP/ES — Ocorrências de Estelionato e Fraude

**Instituição:** Secretaria de Estado da Segurança Pública e Defesa Social do Espírito Santo (SESP/ES)
**Fonte:** Portal de Dados Abertos do Governo do Estado do Espírito Santo
**Dataset:** Estelionato e Fraude
**Formato:** CSV
**Período utilizado:** janeiro de 2023 a dezembro de 2025
**Página oficial:** https://dados.es.gov.br/dataset/estelionato-fraude

| Período | Arquivo (`raw/sesp-es/estelionato-fraude/`) |
|---|---|
| 2023–2024 | `estelionato-e-fraude.csv` |
| 2025 | `estelionato-e-fraude-2025.csv` |

---

## IBGE — População municipal

**Instituição:** Instituto Brasileiro de Geografia e Estatística (IBGE)
**Granularidade:** município, anual

Arquivos coletados em `raw/ibge/populacao/`:

| Ano | Arquivo | Fonte | Usado no modelo |
|---|---|---|---|
| 2018 | `estimativa_populacao_2018.xls` | Estimativas da População | Não |
| 2019 | `estimativa_populacao_2019.xls` | Estimativas da População | Não |
| 2021 | `estimativa_populacao_2021.xls` | Estimativas da População | Não |
| 2022 | `populacao_censo_2022.xls` | Censo Demográfico 2022 | Não |
| 2023 | `populacao_tcu_2023.xls` | Relação da População dos Municípios para o TCU | Sim |
| 2024 | `estimativa_populacao_2024.xls` | Estimativas da População | Sim |
| 2025 | `estimativa_populacao_2025.xls` | Estimativas da População | Sim |

Apenas os anos de 2023 a 2025, que coincidem com o período das ocorrências, são usados no cálculo das taxas. Para 2023 foi usada a Relação da População dos Municípios para o TCU, que tem metodologia diferente das estimativas anuais. Os anos anteriores foram coletados na fase exploratória e mantidos como registro.

Páginas oficiais:
- https://www.ibge.gov.br/estatisticas/sociais/populacao/9103-estimativas-de-populacao.html
- https://www.ibge.gov.br/estatisticas/sociais/populacao/37734-relacao-da-populacao-dos-municipios-para-publicacao-no-tcu.html
- https://www.ibge.gov.br/estatisticas/sociais/populacao/22827-censo-demografico-2022.html

---

## IBGE — Malha municipal

Arquivo `geo/municipios-es.json`, obtido da API de Malhas Geográficas do IBGE (versão 3), com os 78 municípios do Espírito Santo em qualidade intermediária. Cada município é identificado pelo código IBGE de 7 dígitos (campo `codarea`).

**Origem:** https://servicodados.ibge.gov.br/api/v3/malhas/estados/32?formato=application/vnd.geo+json&qualidade=intermediaria&intrarregiao=municipio
**Documentação:** https://servicodados.ibge.gov.br/api/docs/malhas?versao=3
**Data de acesso:** 30/11/2026

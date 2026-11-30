# Dados processados

Arquivos gerados pelo notebook a partir dos dados originais em `data/raw/`. Todos usam separador `;` e codificação Latin-1, exceto o painel de modelagem (separador `,`, UTF-8).

| Arquivo | Conteúdo |
|---|---|
| `sesp-es/estelionato-fraude/estelionato-e-fraude-es-clean.csv` | Ocorrências de 2023 e 2024 após a limpeza, uma linha por registro (data do fato, tipo de local, município, `ano`, `mes`, indicador `ambiente_web` etc.) |
| `sesp-es/estelionato-fraude/estelionato-e-fraude-2025-es-clean.csv` | Ocorrências de 2025, mesma estrutura |
| `ibge/populacao/populacao-es-clean.csv` | População dos 78 municípios do ES em 2023, 2024 e 2025, com o código IBGE (5 dígitos finais) |
| `modelagem/painel_municipal_mensal.csv` | Painel município-mês usado no treinamento e na aplicação |

## Painel de modelagem

2.808 linhas (78 municípios × 36 meses, de janeiro de 2023 a dezembro de 2025). Meses sem ocorrência aparecem com zero.

| Coluna | Descrição |
|---|---|
| `ano`, `mes`, `municipio` | Identificação da observação (nome do município em maiúsculas, sem acentos) |
| `total_ocorrencias` | Número de registros no mês |
| `ocorrencias_web` | Registros classificados como associados ao ambiente Web |
| `populacao` | População do município no ano |
| `taxa_100k_total` | Ocorrências por 100 mil habitantes (variável-alvo) |
| `taxa_100k_web` | Ocorrências Web por 100 mil habitantes |
| `taxa_lag_1`, `taxa_lag_2`, `taxa_lag_3` | Taxa de 1, 2 e 3 meses antes |
| `media_movel_3m`, `media_movel_6m` | Média da taxa nos 3 e 6 meses anteriores (sem o mês corrente) |

As colunas de lag e média móvel ficam vazias nos primeiros meses de cada município, por falta de histórico.

O painel pode ser regenerado com `src/pipeline.py` (função `gerar_painel`), e o teste `tests/test_pipeline.py` verifica que o resultado é idêntico ao arquivo versionado.

# Backlog de Requisitos

| ID | Prioridade | História de usuário | Critério de aceitação | Status | Onde no MVP |
| --- | --- | --- | --- | --- | --- |
| US01 | Alta | Como analista de segurança pública, quero visualizar a taxa mensal de estelionato e fraude por município para comparar localidades de diferentes tamanhos populacionais. | O sistema deve apresentar a taxa por 100 mil habitantes por município e mês. | Concluída | Aba Análise por Município (gráfico e histórico mensal) |
| US02 | Alta | Como analista de segurança pública, quero acompanhar a evolução histórica das ocorrências para identificar tendências e possíveis padrões sazonais. | Deve ser possível visualizar a evolução mensal das ocorrências e das taxas. | Concluída | Abas Visão Geral e Análise por Município |
| US03 | Alta | Como analista de segurança pública, quero obter uma estimativa da taxa de ocorrências para o mês seguinte para apoiar análises antecipadas. | O modelo deve gerar uma previsão mensal por município. | Concluída (Sprint 5) | Aba Previsão janeiro/2026 |
| US04 | Alta | Como analista, quero comparar valores previstos e observados para identificar desvios relevantes. | O sistema deve exibir previsão, valor observado e erro da previsão. | Concluída | Aba Predições (2025) |
| US05 | Média | Como analista, quero visualizar um ranking de municípios para identificar aqueles com maior taxa prevista. | O sistema deve ordenar municípios pela taxa prevista para determinado período. | Concluída | Abas Predições (média de 2025) e Previsão janeiro/2026 |
| US06 | Média | Como pesquisador, quero analisar separadamente ocorrências associadas ao ambiente Web para investigar o componente digital das fraudes. | Deve existir filtro ou análise específica dos registros relacionados ao ambiente Web. | Parcial | Proporção Web na Visão Geral e taxa Web por município; não há filtro dedicado nem modelo específico para registros Web |
| US07 | Baixa | Como usuário, quero explorar os resultados em uma aplicação interativa para facilitar a interpretação das análises. | A aplicação deve permitir consultar gráficos, indicadores e previsões. | Concluída | Aplicação Streamlit publicada |

Os critérios de aceitação de US03 e US04 são verificados automaticamente pelos testes de aceite em `tests/test_app.py`.

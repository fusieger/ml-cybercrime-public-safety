# Business Model Canvas

Versão revisada na Sprint 5, com base nos resultados do modelo e na avaliação do MVP com usuários (Sprint 4). As mudanças em relação à versão inicial estão registradas no fim do documento.

## 1. Proposta de Valor

Aplicação web que organiza os registros públicos de estelionato e fraude do Espírito Santo em taxas mensais por 100 mil habitantes, permitindo comparar municípios de portes diferentes, acompanhar a evolução das ocorrências e consultar uma estimativa da taxa para o mês seguinte.

- Comparação justa entre municípios, com taxas normalizadas pela população.
- Estimativa mensal da taxa por município (Random Forest), com o valor de referência do comportamento recente.
- Comparação entre taxa prevista e observada, que destaca períodos fora do padrão histórico.
- Explicações dos indicadores na própria interface, deixando claro que a taxa prevista não é probabilidade individual de vitimização nem indica a causa de um aumento.

## 2. Segmentos de Usuários

- **Principal:** analistas e gestores de segurança pública que acompanham indicadores municipais.
- **Secundário:** pesquisadores e estudantes interessados em criminalidade digital e análise de dados públicos.
- **Ocasional:** jornalistas e cidadãos que buscam informações sobre seu município, apoiados pelas explicações da interface.

## 3. Canais

- Aplicação web pública no Streamlit Community Cloud.
- Repositório no GitHub, com código, dados processados e documentação.
- Artigo científico do projeto.

## 4. Relacionamento com Usuários

- Autoatendimento: a aplicação é autoexplicativa, com textos de apoio para cada indicador.
- Coleta de feedback por formulário, como na avaliação da Sprint 4, para orientar novas versões.
- Issues no GitHub para relatar problemas e sugerir melhorias.

## 5. Atividades-chave

- Coleta e atualização dos dados públicos da SESP/ES e do IBGE.
- Preparação dos dados e construção do painel município-mês.
- Treinamento, avaliação temporal e comparação com baselines.
- Desenvolvimento e manutenção da aplicação.
- Testes automatizados e validação com usuários.

## 6. Recursos-chave

- Dados abertos da SESP/ES (ocorrências) e do IBGE (população e malha municipal).
- Pipeline de dados e modelo Random Forest versionados no repositório.
- Ferramentas: Python, Google Colab, GitHub, GitHub Actions e Streamlit.
- Tempo e conhecimento da equipe.

## 7. Parceiros-chave

- Secretaria de Estado da Segurança Pública e Defesa Social do Espírito Santo (SESP/ES), como fonte dos dados de ocorrências.
- Instituto Brasileiro de Geografia e Estatística (IBGE), como fonte das estimativas populacionais e da malha municipal.
- Universidade Federal da Fronteira Sul (UFFS), como ambiente de desenvolvimento e orientação.
- Possível parceria futura com órgãos de segurança pública para validação com usuários do domínio.

## 8. Estrutura de Custos

- Ferramentas gratuitas e de código aberto; hospedagem no plano gratuito do Streamlit Community Cloud.
- Principal custo: horas da equipe em atualização dos dados, manutenção do modelo e da aplicação.

## 9. Fontes de Receita

Não se aplica: projeto acadêmico, de acesso público e gratuito. Uma eventual continuidade dependeria de apoio institucional (parceria com órgãos públicos ou projetos de pesquisa).

## 10. Benefícios Esperados

- Comparação entre municípios com base em taxas populacionais.
- Identificação de tendências e de períodos fora do padrão histórico.
- Visualização geográfica das taxas observadas e previstas.
- Estimativa da taxa do mês seguinte como referência para análise.
- Apoio à discussão e à tomada de decisão, sem substituir a análise especializada.

---

## Revisões em relação à versão inicial

| Bloco | Versão inicial | Versão revisada | Motivo |
|---|---|---|---|
| Proposta de valor | "Identificar níveis de risco" | Taxas por 100 mil habitantes e taxa prevista | O modelo estima taxa de registros, não risco individual (decisão registrada no artigo) |
| Proposta de valor | — | Explicações dos indicadores na interface | A avaliação da Sprint 4 apontou a explicabilidade como principal ponto de melhoria |
| Segmentos | Quatro segmentos no mesmo nível | Segmento principal, secundário e ocasional | Foco nos usuários para os quais a estimativa mensal é útil |
| Relacionamento | Dashboards e mapas | Autoatendimento com textos de apoio, feedback por formulário e issues | Resultado da avaliação com usuários |
| Recursos-chave | — | Malha municipal do IBGE, testes automatizados | Inclusão dos mapas e da suíte de testes na Sprint 5 |
| Benefícios | "Estimativa de níveis de risco" | "Estimativa da taxa do mês seguinte como referência" | Ajuste de linguagem e entrega da previsão do próximo mês |
| Fontes de receita | Bloco ausente | Não se aplica (projeto acadêmico) | Completa os nove blocos do modelo |

---
title: "Analise do Ecossistema de Desenvolvimento Peixoto-Ops: Commits, Repositorios e Metodologia MRSA"
author: "Luiz Peixoto"
date: "2026-05-13"
CDD: "004.072 - Informatica — Pesquisa e analise de dados"
keywords:
  - ecossistema de desenvolvimento
  - analise de dados juridicos
  - metodologia MRSA
  - commits e repositorios
  - automacao juridica
  - Legal Knowledge Engine
  - escritorio-modelo
abstract: >
  Este artigo apresenta a analise do ecossistema de desenvolvimento
  Peixoto-Ops, com base em 4.693 commits distribuidos em 108 repositorios
  ativos e 34 autores distintos, entre maio de 2025 e abril de 2026.
  O estudo consolida dados de duas bases — o log de commits extraido por
  ferramentas de automacao e o inventario de repositorios — e examina a
  evolucao temporal, a concentracao de atividade, o impacto da metodologia
  MRSA (Matriz Relacional de Subsuncao Argumentativa), a correlacao entre
  casos juridicos reais, e a saude geral do ecossistema. Os resultados
  apontam crescimento exponencial, consolidacao de metodologia proprietaria
  e riscos estruturais de concentracao de conhecimento.
---

# Sumario Executivo

O ecossistema Peixoto-Ops registrou 4.693 commits distribuidos em 108 repositorios ativos, com 34 autores distintos, entre maio de 2025 e abril de 2026. O ponto de inflexao ocorreu em fevereiro de 2026, quando o volume mensal saltou de 16 para 1.348 commits — um crescimento de 84x em 2 meses. Este relatorio consolida a analise das duas bases de dados disponiveis: o log de commits extraido por ferramentas de automacao e o inventario de repositorios mapeado sistematicamente.

# 1. Evolucao Temporal

O grafico de evolucao mensal de commits revela tres fases distintas:

Fase 1 — gestacao (maio/2025 a janeiro/2026): Volume medio de 150 commits por mes. O ecossistema estava sendo construido: ferramentas, patterns, estrutura inicial.

Fase 2 — inflexao (fevereiro/2026): 1.348 commits. O ecossistema atingiu um ponto de inflexao. Tres repositorios nasceram simultaneamente: inv_sa_02, costum_patterns e genesis. Representa o big bang do ecossistema.

Fase 3 — consolidacao (marco a abril/2026): Media de 1.017 commits por mes. Multiplos repositorios sendo criados em paralelo: metodologia MRSA, casos reais, infraestrutura multiagente.

O crescimento de 84x (16 para 1.348 commits por mes) entre dezembro/2025 e fevereiro/2026 representa um raro evento de crescimento explosivo em ecossistemas de conhecimento — tipicamente associado a descoberta de um metodo de trabalho eficaz e a automatizacao de processos repetitivos.

# 2. Top Repositorios

A distribuicao revela uma cauda longa: apenas 15 repositorios concentram a maioria dos commits, enquanto dezenas tem menos de 10. Os 5 mais relevantes para o workflow juridico sao:

| Repositorio | Commits | Funcao |
|---|---|---|
| case-dianne-nicola-ops | 200 | Caso real — laboratorio MRSA |
| case-ops-brainstorm | 200 | Metodologia MRSA 5x5 |
| lke-skills-repo | 200 | Skills e workflows |
| inv_sa_02 | 200 | Vault Obsidian legado |
| costum_patterns | 200 | Patterns Fabric juridicos |

# 3. Distribuicao de Autores

A concentracao em peixoto-ops (65%) reflete a abordagem de automacao: grande parte dos commits e feita por agentes de IA. Os autores humanos — Luiz Peixoto e peixoto — contribuem com 21% combinados. Este padrao e esperado em um ecossistema onde a cognicao e desacoplada entre humanos e agentes.

Desde 12 de abril, 8 novos autores emergiram: APOLLO, Hermes Bot, CERYX e variantes — o ecossistema multiagente esta se consolidando como forca produtiva.

# 4. Evolucao da Metodologia MRSA

O MRSA (Matriz Relacional de Subsuncao Argumentativa) e a metodologia central do ecossistema. Sua evolucao em tres fases:

Fase 1 — gestacao (fevereiro/2026): Antes do MRSA existir como conceito, seus blocos estavam sendo construidos: costum_patterns (patterns Fabric), peixoto-ops-core (Protocolo ROSE, taxonomia CDD), lke-skills-repo (workflows de peticao).

Fase 2 — nascimento (marco/2026, 61 mencoes): O MRSA aparece como conceito nomeado. O caso dianne-nicola-ops se torna o laboratorio vivo. Templates 5x5 sao criados em case-ops-brainstorm. A validacao epistemologica Tarski-Pontes-Popper e incorporada.

Fase 3 — consolidacao (abril/2026, 114 mencoes): O MRSA se expande para novos casos (Tepedino, Wasserman). Surge a necessidade de integrar com Obsidian (plugins Longform e Dataview) e com o pipeline de geracao de documentos ODT/PDF.

O crescimento acumulado mostra uma curva exponencial — a metodologia esta em plena adocao.

# 5. Correlacao entre Casos

A analise revela um padrao claro de amadurecimento:

Dianne Nicola (231 mencoes, 14 repos, 3 autores): O caso-laboratorio. Acumulou conhecimento em 3 meses de trabalho. E o unico com maturidade metodologica completa.

Tepedino (44 mencoes, 9 repos, 1 autor): O caso atual. Com 104 commits no repositorio dedicado, mas risco de bus factor = 1: se algo acontecer com o unico autor, o conhecimento se perde.

Patricia/Cedae (42 mencoes, 7 repos, 2 autores): Caso ativo com distribuicao mais saudavel de conhecimento.

Jose Campos/Gilza (16 mencoes): O blueprint original — a primeira estrutura de peticao modular que deu origem ao PETICAO_BLUEPRINT_V1.

# 6. Tags do Ecossistema

A classificacao por tags revela a natureza tecnologica do ecossistema:

markdown (4.322 commits): A lingua franca. Quase tudo comeca e termina como markdown — desde notas ate documentos juridicos.

python (1.593), json (1.667), yaml (1.425): O tripe tecnologico. Python para scripts e automacao, JSON para dados, YAML para configuracao.

lke (1.015 commits, 20 repos): O ecossistema Legal Knowledge Engine.

juridico (906 commits, 11 repos): O nucleo duro do workflow juridico.

# 7. Saude do Ecossistema

O diagnostico revela pontos de atencao:

36% ativos — Saudaveis, com commits recentes.
29% parados — 46 repositorios sem atividade ha mais de 30 dias. Alguns sao backups e forks, mas outros (genesis, SST-juridico, cnj-orchestrator) continham codigo e conhecimento que podem ser necessarios.
19% em risco — 55 repositorios com 1 unico autor. Se esse autor desaparecer, o conhecimento se perde. Isso inclui o caso Tepedino, o caso atual de maior atividade.
16% novos — Menos de 5 commits, ainda em formacao.

# 8. Conclusao e Recomendacoes

## O que os dados recomendam

1. Consolidar o MRSA no escritorio-modelo: A metodologia esta fragmentada em 11 repositorios. Trazer os templates, documentacao e principios para docs/mrsa/ dentro do escritorio-modelo, tornando-o a unica fonte de verdade.

2. Mitigar o bus factor do Tepedino: 104 commits, 1 autor. Mapear o conhecimento e distribuir para outros autores ou documentar procedimentalmente.

3. Fechar o pipeline MRSA para Obsidian para ODT: O MRSA produz analises, mas elas nao fluem automaticamente para o template de peticao. Os plugins Longform e Dataview estao instalados mas nao configurados.

4. Integrar SOUL, skin e persona: Os conceitos estao emergindo (17 mencoes combinadas). O hermes_lab tem a SOUL Universal e a persona mrsa_analyst. Integrar ao escritorio-modelo enquanto o conceito ainda esta sendo formado.

## O que nao fazer

Nao ressuscitar repositorios parados sem necessidade (genesis, Fabric, SST-juridico). Nao criar novos repositorios sem consolidar os 108 existentes primeiro. Nao reproduzir documentacao que ja existe — extrair e referenciar.

---

## Referencias

- Base de commits: commit_log_completo.csv (4.693 registros)
- Inventario de repositorios: inventario_completo.json (125 repositorios)
- Periodo de analise: maio/2025 a abril/2026

## Disclaimer de Protecao de Dados (LGPD)

Este artigo utiliza exclusivamente dados agregados e anonimizados de engenharia de software (contagem de commits, repositorios, autores e tags). Nenhum dado pessoal de partes em processos judiciais, dados sensiveis ou informacoes protegidas por sigilo profissional (art. 7o, II, do Estatuto da Advocacia) foi divulgado. O autor nao se responsabiliza pelo uso indevido das informacoes aqui contidas para fins diversos da analise academica ou profissional do ecossistema de desenvolvimento. Para fins de conformidade com a Lei Geral de Protecao de Dados Pessoais (Lei no 13.709/2018), os dados referem-se exclusivamente a metadados de desenvolvimento de software e nao constituem base de tratamento de dados pessoais.

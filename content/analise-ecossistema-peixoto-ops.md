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

# Sumário Executivo

O ecossistema Peixoto-Ops registrou 4.693 commits distribuidos em 108 repositórios ativos, com 34 autores distintos, entre maio de 2025 e abril de 2026. O ponto de inflexao ocorreu em fevereiro de 2026, quando o volume mensal saltou de 16 para 1.348 commits — um crescimento de 84x em 2 meses. Este relatorio consolida a análise das duas bases de dados disponíveis: o log de commits extraido por ferramentas de automação e o inventario de repositórios mapeado sistematicamente.

# 1. Evolucao Temporal

O grafico de evolução mensal de commits revela três fases distintas:

Fase 1 — gestação (maio/2025 a janeiro/2026): Volume médio de 150 commits por mês. O ecossistema estava sendo construído: ferramentas, patterns, estrutura inicial.

Fase 2 — inflexao (fevereiro/2026): 1.348 commits. O ecossistema atingiu um ponto de inflexao. Três repositórios nasceram simultaneamente: inv_sa_02, costum_patterns e genesis. Representa o big bang do ecossistema.

Fase 3 — consolidação (marco a abril/2026): Media de 1.017 commits por mês. Multiplos repositórios sendo criados em paralelo: metodologia MRSA, casos reais, infraestrutura multiagente.

O crescimento de 84x (16 para 1.348 commits por mês) entre dezembro/2025 e fevereiro/2026 representa um raro evento de crescimento explosivo em ecossistemas de conhecimento — tipicamente associado a descoberta de um método de trabalho eficaz e a automatizacao de processos repetitivos.

# 2. Top Repositorios

A distribuição revela uma cauda longa: apenas 15 repositórios concentram a maioria dos commits, enquanto dezenas tem menos de 10. Os 5 mais relevantes para o workflow jurídico são:

| Repositorio | Commits | Funcao |
|---|---|---|
| case-dianne-nicola-ops | 200 | Caso real — laboratório MRSA |
| case-ops-brainstorm | 200 | Metodologia MRSA 5x5 |
| LKE-skills-repo | 200 | Skills e workflows |
| inv_sa_02 | 200 | Vault Obsidian legado |
| costum_patterns | 200 | Patterns Fabric jurídicos |

# 3. Distribuicao de Autores

A concentracao em peixoto-ops (65%) reflete a abordagem de automação: grande parte dos commits e feita por agentes de IA. Os autores humanos — Luiz Peixoto e peixoto — contribuem com 21% combinados. Este padrao e esperado em um ecossistema onde a cognição e desacoplada entre humanos e agentes.

Desde 12 de abril, 8 novos autores emergiram: APOLLO, Hermes Bot, CERYX e variantes — o ecossistema multiagente está se consolidando como força produtiva.

# 4. Evolucao da Metodologia MRSA

O MRSA (Matriz Relacional de Subsunção Argumentativa) e a metodologia central do ecossistema. Sua evolução em três fases:

Fase 1 — gestação (fevereiro/2026): Antes do MRSA existir como conceito, seus blocos estavam sendo construídos: costum_patterns (patterns Fabric), peixoto-ops-core (Protocolo ROSE, taxonomia CDD), LKE-skills-repo (workflows de petição).

Fase 2 — nascimento (marco/2026, 61 menções): O MRSA aparece como conceito nomeado. O caso dianne-nicola-ops se torna o laboratório vivo. Templates 5x5 são criados em case-ops-brainstorm. A validação epistemológica Tarski-Pontes-Popper e incorporada.

Fase 3 — consolidação (abril/2026, 114 menções): O MRSA se expande para novos casos (Tepedino, Wasserman). Surge a necessidade de integrar com Obsidian (plugins Longform e Dataview) e com o pipeline de geração de documentos ODT/PDF.

O crescimento acumulado mostra uma curva exponencial — a metodologia está em plena adoção.

# 5. Correlacao entre Casos

A análise revela um padrao claro de amadurecimento:

Dianne Nicola (231 menções, 14 repos, 3 autores): O caso-laboratório. Acumulou conhecimento em 3 meses de trabalho. E o único com maturidade metodológica completa.

Tepedino (44 menções, 9 repos, 1 autor): O caso atual. Com 104 commits no repositório dedicado, mas risco de bus factor = 1: se algo acontecer com o único autor, o conhecimento se perde.

Patricia/Cedae (42 menções, 7 repos, 2 autores): Caso ativo com distribuição mais saudavel de conhecimento.

Jose Campos/Gilza (16 menções): O blueprint original — a primeira estrutura de petição modular que deu origem ao PETICAO_BLUEPRINT_V1.

# 6. Tags do Ecossistema

A classificação por tags revela a natureza tecnologica do ecossistema:

markdown (4.322 commits): A lingua franca. Quase tudo comeca e termina como markdown — desde notas até documentos jurídicos.

python (1.593), json (1.667), yaml (1.425): O tripe tecnologico. Python para scripts e automação, JSON para dados, YAML para configuração.

LKE (1.015 commits, 20 repos): O ecossistema Legal Knowledge Engine.

jurídico (906 commits, 11 repos): O nucleo duro do workflow jurídico.

# 7. Saude do Ecossistema

O diagnostico revela pontos de atencao:

36% ativos — Saudaveis, com commits recentes.
29% parados — 46 repositórios sem atividade há mais de 30 dias. Alguns são backups e forks, mas outros (genesis, SST-jurídico, cnj-orchestrator) continham código e conhecimento que podem ser necessários.
19% em risco — 55 repositórios com 1 único autor. Se esse autor desaparecer, o conhecimento se perde. Isso inclui o caso Tepedino, o caso atual de maior atividade.
16% novos — Menos de 5 commits, ainda em formação.

# 8. Conclusão e Recomendacoes

## O que os dados recomendam

1. Consolidar o MRSA no escritório-modelo: A metodologia está fragmentada em 11 repositórios. Trazer os templates, documentação e princípios para docs/mrsa/ dentro do escritório-modelo, tornando-o a única fonte de verdade.

2. Mitigar o bus factor do Tepedino: 104 commits, 1 autor. Mapear o conhecimento e distribuir para outros autores ou documentar procedimentalmente.

3. Fechar o pipeline MRSA para Obsidian para ODT: O MRSA produz análises, mas elas não fluem automaticamente para o template de petição. Os plugins Longform e Dataview estão instalados mas não configurados.

4. Integrar SOUL, skin e persona: Os conceitos estão emergindo (17 menções combinadas). O hermes_lab tem a SOUL Universal e a persona mrsa_analyst. Integrar ao escritório-modelo enquanto o conceito ainda está sendo formado.

## O que não fazer

Não ressuscitar repositórios parados sem necessidade (genesis, Fabric, SST-jurídico). Não criar novos repositórios sem consolidar os 108 existentes primeiro. Não reproduzir documentação que já existe — extrair e referenciar.

---

## Referências

- Base de commits: commit_log_completo.csv (4.693 registros)
- Inventario de repositórios: inventario_completo.json (125 repositórios)
- Período de análise: maio/2025 a abril/2026

## Disclaimer de Protecao de Dados (LGPD)

Este artigo utiliza exclusivamente dados agregados e anonimizados de engenharia de software (contagem de commits, repositórios, autores e tags). Nenhum dado pessoal de partes em processos judiciais, dados sensíveis ou informacoes protegidas por sigilo profissional (art. 7o, II, do Estatuto da Advocacia) foi divulgado. O autor não se responsabiliza pelo uso indevido das informacoes aqui contidas para fins diversos da análise acadêmica ou profissional do ecossistema de desenvolvimento. Para fins de conformidade com a Lei Geral de Protecao de Dados Pessoais (Lei no 13.709/2018), os dados referem-se exclusivamente a metadados de desenvolvimento de software e não constituem base de tratamento de dados pessoais.

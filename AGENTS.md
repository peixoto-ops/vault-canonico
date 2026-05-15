# AGENTS.md — vault-canonico

## Responsável
- **HERMES** (Aspire) — build, deploy, manutenção
- **APOLLO** — conteúdo, pesquisa, artigos novos

## Pipeline de Conteúdo

1. Escrever artigo em `content/`
2. `npx quartz build` — verifica erros
3. Git commit + push para `main`
4. CERYX: `cd /var/www/vault-canonico && rsync -avz peixoto@aspire:~/workspace/vault-canonico/public/ ./`

## Deploy

**Atual:** Manual via rsync do Aspire para CERYX.
**Futuro:** GitHub Actions (quando repo for público ou mudar para Cloudflare Pages).

```bash
# Atualizar deploy manual
rsync -avz --delete ~/workspace/vault-canonico/public/ root@ceryx:/var/www/vault-canonico/
```

## Artigos Publicados (11)
- alimentos-compensatorios-tutela-urgencia
- analise-ecossistema-peixoto-ops
- avaliacao-tecnico-juridica-etaic
- geiko-conceito-aplicacoes
- infracao-ambiental-etaic-reparacao
- insights-estrategicos-mrsa
- partilha-bens-divorcio-litigioso
- politica-privacidade-lgpd-escritorio-advocacia
- primazia-resultado-ecologico-sancoes-ambientais
- recuperacao-ambiental-vs-demolicao

## Onda 3: Onboarding Segalla (Pendente)
1. Dar acesso Tailscale à mesh
2. Capacitar no pipeline Fase 0-1-2
3. Processar caso real com base de precedentes dele

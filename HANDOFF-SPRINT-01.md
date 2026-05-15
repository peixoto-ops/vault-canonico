# Handoff — Sprint 01

## Status: ✅ Concluída

### O que foi feito

- **Revisão ortográfica de 11 artigos** do vault-canonico (Ondas 1 e 2)
  - Artigos 1–6 (sprints anteriores): acentos, crases, concordância
  - Artigos 7–11 (neste sprint): correções de acentuação em títulos, descrições e corpo do texto
- **Deploy no CERYX** via rsync com `--delete` para `/var/www/vault-canonico/`
- **Nginx configurado** para servir o vault em https://app.luizpeixoto.com/vault/
- **Links corrigidos** no `index.md` e entre artigos
- **Ortografia revisada** nos 5 arquivos finais:
  1. `partilha-bens-divorcio-litigioso.md` — 9 correções (Divórcio, Jurisprudência, Análise, critérios, Código Civil, doutrinário, é, referência)
  2. `politica-privacidade-lgpd-escritorio-advocacia.md` — 1 correção (esta política)
  3. `primazia-resultado-ecologico-sancoes-ambientais.md` — 1 correção (esta última)
  4. `recuperacao-ambiental-vs-demolicao.md` — 5 correções (Recuperação, Análise, demolição, manutenção, esta decisão)
  5. `index.md` — 5 correções (Título em todas as tabelas)

### URLs

- **Site:** https://app.luizpeixoto.com/vault/

### Próximos Passos (Sprint 02)

1. **Onda 3 — Onboarding Segalla**
   - Dar acesso Tailscale à mesh
   - Capacitar no pipeline Fase 0-1-2
   - Processar caso real com base de precedentes dele
2. **DNS dedicado** (ex: vault.luizpeixoto.com)
3. **CI/CD** (GitHub Actions ou Cloudflare Pages)
4. **Ajustar `baseUrl`** no Quartz config se necessário

---

_Handoff gerado em 2026-05-15_

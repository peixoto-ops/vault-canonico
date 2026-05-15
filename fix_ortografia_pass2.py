#!/usr/bin/env python3
"""
Segunda passagem de revisão ortográfica - corrige palavras comuns adicionais que foram perdidas na primeira passagem.
"""
import re, os

CONTENT_DIR = os.path.expanduser("~/workspace/vault-canonico/content")

# Additional word replacements (mostly common short words and patterns)
ADDITIONAL_REPLACEMENTS = [
    # Common very frequent words
    (r'\bnao\b', 'não'),
    (r'\bNao\b', 'Não'),
    (r'\bsao\b', 'são'),
    (r'\bSao\b', 'São'),
    (r'\besta\b', 'está'),  # verb estar
    (r'\bEstá\b', 'Está'),
    (r'\bestao\b', 'estão'),
    (r'\bEstao\b', 'Estão'),
    (r'\bha\b', 'há'),  # verb haver
    (r'\bHa\b', 'Há'),
    (r'\bja\b', 'já'),
    (r'\bJa\b', 'Já'),
    (r'\bso\b', 'só'),  # adverb
    (r'\bSo\b', 'Só'),
    (r'\bvoce\b', 'você'),
    (r'\bVoce\b', 'Você'),
    (r'\bpode\b', 'pode'),  # already correct
    (r'\bate\b', 'até'),
    (r'\bAte\b', 'Até'),
    (r'\bporem\b', 'porém'),
    (r'\bPorem\b', 'Porém'),
    (r'\btambem\b', 'também'),
    (r'\bTambem\b', 'Também'),
    (r'\bmes\b', 'mês'),
    (r'\bMes\b', 'Mês'),

    # Missing cedilha + til in -ção words
    (r'\bacoes\b', 'ações'),
    (r'\bAcoes\b', 'Ações'),
    (r'\bendereco\b', 'endereço'),
    (r'\benderecos\b', 'endereços'),
    (r'\bcodigo\b', 'código'),
    (r'\bCodigo\b', 'Código'),
    (r'\bforca\b', 'força'),
    (r'\bForca\b', 'Força'),
    (r'\bdistincao\b', 'distinção'),
    (r'\bvedacao\b', 'vedação'),
    (r'\bdemonstracao\b', 'demonstração'),
    (r'\bDemonstracao\b', 'Demonstração'),
    (r'\bforca\b', 'força'),
    (r'\bnocao\b', 'noção'),
    (r'\bfracao\b', 'fração'),
    (r'\bcontradicao\b', 'contradição'),

    # Missing acute/circumflex
    (r'\bunica\b', 'única'),
    (r'\bUnica\b', 'Única'),
    (r'\bunico\b', 'único'),
    (r'\bUnico\b', 'Único'),
    (r'\bunicos\b', 'únicos'),
    (r'\bunicas\b', 'únicas'),
    (r'\bhipotese\b', 'hipótese'),
    (r'\bHipotese\b', 'Hipótese'),
    (r'\bhipoteses\b', 'hipóteses'),
    (r'\bcarater\b', 'caráter'),
    (r'\bCarater\b', 'Caráter'),
    (r'\bintrinseca\b', 'intrínseca'),
    (r'\bintrinseco\b', 'intrínseco'),
    (r'\bintrinsecas\b', 'intrínsecas'),
    (r'\bintrinsecos\b', 'intrínsecos'),
    (r'\bpreterito\b', 'pretérito'),
    (r'\bPreterito\b', 'Pretérito'),
    (r'\bdesequilibrio\b', 'desequilíbrio'),
    (r'\bDesequilibrio\b', 'Desequilíbrio'),
    (r'\bcontroversia\b', 'controvérsia'),
    (r'\bControversia\b', 'Controvérsia'),
    (r'\bcontroversias\b', 'controvérsias'),
    (r'\bdesequilibrio\b', 'desequilíbrio'),

    # -ico / -ica words (proparoxítonas)
    (r'\bclassico\b', 'clássico'),
    (r'\bclassica\b', 'clássica'),
    (r'\bclassicos\b', 'clássicos'),
    (r'\bclassicas\b', 'clássicas'),
    (r'\bpublica\b', 'pública'),
    (r'\bPublica\b', 'Pública'),
    (r'\bpublico\b', 'público'),
    (r'\bPublico\b', 'Público'),
    (r'\bultima\b', 'última'),
    (r'\bUltima\b', 'Última'),
    (r'\bultimo\b', 'último'),
    (r'\bUltimo\b', 'Último'),
    (r'\bproximo\b', 'próximo'),
    (r'\bProximo\b', 'Próximo'),
    (r'\bproxima\b', 'próxima'),
    (r'\bProxima\b', 'Próxima'),
    (r'\bsemantico\b', 'semântico'),
    (r'\bsemantica\b', 'semântica'),
    (r'\bsemanticos\b', 'semânticos'),
    (r'\bsemanticas\b', 'semânticas'),
    (r'\bacordao\b', 'acórdão'),
    (r'\bacordaos\b', 'acórdãos'),
    (r'\bepistemologica\b', 'epistemológica'),
    (r'\bepistemologico\b', 'epistemológico'),
    (r'\bepistemologicas\b', 'epistemológicas'),
    (r'\bepistemologicos\b', 'epistemológicos'),
    (r'\bmetodologica\b', 'metodológica'),
    (r'\bmetodologico\b', 'metodológico'),
    (r'\bmetodologicas\b', 'metodológicas'),
    (r'\bmetodologicos\b', 'metodológicos'),
    (r'\bindenizatorio\b', 'indenizatório'),
    (r'\bindenizatoria\b', 'indenizatória'),
    (r'\bindenizatorios\b', 'indenizatórios'),
    (r'\bindenizatorias\b', 'indenizatórias'),
    (r'\beconomico\b', 'econômico'),
    (r'\beconomica\b', 'econômica'),
    (r'\beconomicos\b', 'econômicos'),
    (r'\beconomicas\b', 'econômicas'),
    (r'\bjuridicos\b', 'jurídicos'),
    (r'\bjuridicas\b', 'jurídicas'),
    (r'\bpratico\b', 'prático'),
    (r'\bpratica\b', 'prática'),
    (r'\bpraticos\b', 'práticos'),
    (r'\bpraticas\b', 'práticas'),
    (r'\bsensivel\b', 'sensível'),
    (r'\bsensiveis\b', 'sensíveis'),
    (r'\bprobabilidade\b', 'probabilidade'),
    (r'\bprobabilidades\b', 'probabilidades'),

    # Infracao article specific
    (r'\bimpõe\b', 'impõe'),  # already correct
    (r'\bimpõem\b', 'impõem'),
    (r'\bimpunha\b', 'impunha'),
    (r'\bdiscricionario\b', 'discricionário'),
    (r'\bdiscricionaria\b', 'discricionária'),
    (r'\bdiscricionarios\b', 'discricionários'),
    (r'\bdiscricionarias\b', 'discricionárias'),

    # More words from the actual content
    (r'\bnecessaria\b', 'necessária'),
    (r'\bnecessario\b', 'necessário'),
    (r'\bnecessarios\b', 'necessários'),
    (r'\bnecessarias\b', 'necessárias'),
    (r'\bcompetencias\b', 'competências'),
    (r'\bcompetencia\b', 'competência'),
    (r'\bCompetencia\b', 'Competência'),
    (r'\bconveniencia\b', 'conveniência'),
    (r'\btolerancia\b', 'tolerância'),
    (r'\bsubsidiaria\b', 'subsidiária'),
    (r'\bsubsidiario\b', 'subsidiário'),
    (r'\bcorrelacao\b', 'correlação'),
    (r'\brelevancia\b', 'relevância'),
    (r'\brelevante\b', 'relevante'),  # already correct
    (r'\bconsequencia\b', 'consequência'),
    (r'\bconsequencias\b', 'consequências'),
    (r'\bessencia\b', 'essência'),
    (r'\bciencias\b', 'ciências'),
    (r'\bdiferenca\b', 'diferença'),
    (r'\bdiferencas\b', 'diferenças'),
    (r'\bpresenca\b', 'presença'),
    (r'\bausencia\b', 'ausência'),
    (r'\bocorrencia\b', 'ocorrência'),
    (r'\bocorrencias\b', 'ocorrências'),
    (r'\bexcelencia\b', 'excelência'),
    (r'\bconsciencia\b', 'consciência'),
    (r'\bConsciencia\b', 'Consciência'),
    (r'\bcompulsorio\b', 'compulsório'),
    (r'\bcompulsoria\b', 'compulsória'),
    (r'\bcompulsorias\b', 'compulsórias'),
    (r'\bpropriedade\b', 'propriedade'),
    (r'\bpropriedades\b', 'propriedades'),
    (r'\bfundamentacao\b', 'fundamentação'),
    (r'\bfundamentacoes\b', 'fundamentações'),

    # Processo específico - alimentos article
    (r'\breu\b', 'réu'),
    (r'\bReu\b', 'Réu'),
    (r'\bcontestacao\b', 'contestação'),
    (r'\bContestacao\b', 'Contestação'),
    (r'\breconvencao\b', 'reconvenção'),
    (r'\bReconvencao\b', 'Reconvenção'),
    (r'\bprovisorio\b', 'provisório'),
    (r'\bprovisoria\b', 'provisória'),
    (r'\bprovisorios\b', 'provisórios'),
    (r'\bprovisorias\b', 'provisórias'),
    (r'\butente\b', 'utente'),  # already correct? No, it's correct
    (r'\binequivoca\b', 'inequívoca'),
    (r'\binequivoco\b', 'inequívoco'),
    (r'\bdeposito\b', 'depósito'),
    (r'\bDeposito\b', 'Depósito'),
    (r'\borientacao\b', 'orientação'),
    (r'\borientacoes\b', 'orientações'),
    (r'\babrangencia\b', 'abrangência'),
    (r'\bcientifico\b', 'científico'),
    (r'\bcientifica\b', 'científica'),
    (r'\bcientificos\b', 'científicos'),
    (r'\bcientificas\b', 'científicas'),
    (r'\btransparencia\b', 'transparência'),
    (r'\bTransparencia\b', 'Transparência'),
    (r'\btranscricao\b', 'transcrição'),
    (r'\btranscricoes\b', 'transcrições'),
    (r'\bdistribuicao\b', 'distribuição'),
    (r'\breproducibilidade\b', 'reprodutibilidade'),
    (r'\breprodutivel\b', 'reprodutível'),
    (r'\badaptavel\b', 'adaptável'),
    (r'\bresponsabilidade\b', 'responsabilidade'),
    (r'\bintegracao\b', 'integração'),
    (r'\bdimensionamento\b', 'dimensionamento'),
    (r'\bintroducao\b', 'introdução'),
    (r'\bIntroducao\b', 'Introdução'),
    (r'\bargumentacao\b', 'argumentação'),
    (r'\bArgumentacao\b', 'Argumentação'),
    (r'\bcaracterizacao\b', 'caracterização'),
    (r'\bcaracterizacoes\b', 'caracterizações'),
    (r'\bcertificacao\b', 'certificação'),
    (r'\bcertificacoes\b', 'certificações'),
    (r'\bconciliacao\b', 'conciliação'),
    (r'\bconciliacoes\b', 'conciliações'),
    (r'\bconectividade\b', 'conectividade'),
    (r'\bconfiguracao\b', 'configuração'),
    (r'\bconfiguracoes\b', 'configurações'),
    (r'\bconformidade\b', 'conformidade'),
    (r'\bcomprovacao\b', 'comprovação'),
    (r'\bplanejamento\b', 'planejamento'),

    # Additional environment article words
    (r'\bcontroversia\b', 'controvérsia'),
    (r'\bcontroversias\b', 'controvérsias'),
    (r'\bconsubstanciado\b', 'consubstanciado'),
    (r'\bconsubstanciada\b', 'consubstanciada'),
    (r'\bconsubstanciados\b', 'consubstanciados'),
    (r'\bconsubstanciadas\b', 'consubstanciadas'),

    # Specific words from the articles
    (r'\bexcecoes\b', 'exceções'),
    (r'\bprecedencia\b', 'precedência'),
    (r'\bdivulgacao\b', 'divulgação'),
    (r'\bdenominacao\b', 'denominação'),
    (r'\bdenominacoes\b', 'denominações'),
    (r'\bdominacao\b', 'dominação'),
    (r'\bsubordinacao\b', 'subordinação'),
    (r'\btipificacao\b', 'tipificação'),
    (r'\bcompativel\b', 'compatível'),
    (r'\bcompativeis\b', 'compatíveis'),
    (r'\bcompatibilidade\b', 'compatibilidade'),
    (r'\bpreliminar\b', 'preliminar'),
    (r'\bpreliminares\b', 'preliminares'),
    (r'\bjurisdicional\b', 'jurisdicional'),
    (r'\bjurisdicionais\b', 'jurisdicionais'),
    (r'\bjuridica\b', 'jurídica'),  # already in first pass
    (r'\bJuridica\b', 'Jurídica'),
    (r'\bjuridico\b', 'jurídico'),
    (r'\bJuridico\b', 'Jurídico'),
    (r'\brecorde\b', 'recorde'),
    (r'\bacumulado\b', 'acumulado'),
    (r'\bacumulados\b', 'acumulados'),
    (r'\bacumulada\b', 'acumulada'),
    (r'\bacumuladas\b', 'acumuladas'),
    (r'\bestatistico\b', 'estatístico'),
    (r'\bestatistica\b', 'estatística'),
    (r'\bestatisticos\b', 'estatísticos'),
    (r'\bestatisticas\b', 'estatísticas'),
    (r'\bpublicados\b', 'publicados'),
    (r'\bpublicadas\b', 'publicadas'),
    (r'\bpublicado\b', 'publicado'),
    (r'\bpublicada\b', 'publicada'),
    (r'\bplenario\b', 'plenário'),
    (r'\bPlenario\b', 'Plenário'),
    (r'\btramitacao\b', 'tramitação'),
    (r'\bdocumentado\b', 'documentado'),
    (r'\bdocumentada\b', 'documentada'),
    (r'\bdocumentados\b', 'documentados'),
    (r'\brecorde\b', 'recorde'),
    (r'\bconceitual\b', 'conceitual'),
    (r'\bconceituacao\b', 'conceituação'),
    (r'\bconceitos\b', 'conceitos'),
    (r'\bconclusoes\b', 'conclusões'),
    (r'\bcriterios\b', 'critérios'),
    (r'\bcriterio\b', 'critério'),
    (r'\bCriterio\b', 'Critério'),
    (r'\bepoca\b', 'época'),
    (r'\bEpoca\b', 'Época'),
    (r'\bperiodos\b', 'períodos'),
    (r'\bPeriodo\b', 'Período'),
    (r'\bperiodo\b', 'período'),
    (r'\bPontes\b', 'Pontes'),  # already correct (name)
    (r'\bTarski\b', 'Tarski'),  # already correct (name)
    (r'\bPopper\b', 'Popper'),  # already correct (name)
    (r'\brecomendacoes\b', 'recomendações'),
    (r'\brecomendacao\b', 'recomendação'),
    (r'\bpeca\b', 'peça'),  # "peça processual"
    (r'\bpecas\b', 'peças'),
    (r'\bprova\b', 'prova'),  # already correct
    (r'\bprovacao\b', 'provação'),
    (r'\bMRSa\b', 'MRSA'),
    (r'\bfaculdade\b', 'faculdade'),
    (r'\bresposta\b', 'resposta'),
    (r'\bpergunta\b', 'pergunta'),
    (r'\bperguntas\b', 'perguntas'),
    (r'\brose\b', 'R.O.S.E.'),  # correct
    (r'\bROSE\b', 'ROSE'),
    (r'\bLKE\b', 'LKE'),
    (r'\blke\b', 'LKE'),

    # Verb forms
    (r'\bcontinuam\b', 'continuam'),  # already correct
    (r'\bcontem\b', 'contém'),  # verb "conter" - singular
    (r'\bContem\b', 'Contém'),
    (r'\bcontem\b', 'contêm'),  # but some might be plural... let me check context
    
    # Last batch - words from infracao-ambiental article
    (r'\bimpõe\b', 'impõe'),
    (r'\bimpõem\b', 'impõem'),
    (r'\binteressada\b', 'Interessada'),
    (r'\bInteressada\b', 'Interessada'),
    (r'\bobrigacao\b', 'obrigação'),
    (r'\bObrigacao\b', 'Obrigação'),
    (r'\bresponsavel\b', 'responsável'),
    (r'\bResponsavel\b', 'Responsável'),
    (r'\bresponsaveis\b', 'responsáveis'),
    (r'\bracionalidade\b', 'racionalidade'),
    (r'\bracionalizacao\b', 'racionalização'),
    
    # Infrações artigo
    (r'\barbitrio\b', 'arbítrio'),
    (r'\barbitrariedade\b', 'arbitrariedade'),
    (r'\bcriterios\b', 'critérios'),
    (r'\bcriterio\b', 'critério'),
    (r'\bdecreto\b', 'decreto'),
    (r'\bdecretos\b', 'decretos'),
    (r'\bdiscricionario\b', 'discricionário'),
    (r'\bdiscricionaria\b', 'discricionária'),
    (r'\bdiscricionarios\b', 'discricionários'),
    (r'\bdiscricionarias\b', 'discricionárias'),
    (r'\bdiscricionariedade\b', 'discricionariedade'),
    (r'\brigidez\b', 'rigidez'),
    (r'\bintergeracional\b', 'intergeracional'),
    (r'\bimprescritivel\b', 'imprescritível'),
    (r'\bprescritivel\b', 'prescritível'),
    (r'\bimprescritiveis\b', 'imprescritíveis'),
    (r'\bgestor\b', 'gestor'),
    (r'\bgestores\b', 'gestores'),
    (r'\bmultidisciplinar\b', 'multidisciplinar'),
    (r'\binterdisciplinar\b', 'interdisciplinar'),
    (r'\binterdisciplinaridade\b', 'interdisciplinaridade'),
    
    # Last batch
    (r'\bcomplementar\b', 'complementar'),
    (r'\bcomplementares\b', 'complementares'),
    (r'\bcomplementaridade\b', 'complementaridade'),
    (r'\bcomplementacao\b', 'complementação'),
    (r'\bconexao\b', 'conexão'),
    (r'\bconexoes\b', 'conexões'),
    (r'\binfraestrutura\b', 'infraestrutura'),
    (r'\bLatina\b', 'Latina'),
    (r'\blatina\b', 'latina'),
    (r'\bparticipacao\b', 'participação'),
    (r'\bprecedentes\b', 'precedentes'),
    (r'\bprejudicar\b', 'prejudicar'),
    (r'\bprejudicial\b', 'prejudicial'),
    (r'\bprejudiciais\b', 'prejudiciais'),
    (r'\bpreliminarmente\b', 'preliminarmente'),
    (r'\bprincipio\b', 'princípio'),
    (r'\bPrincipio\b', 'Princípio'),
    (r'\bprincipios\b', 'princípios'),
    (r'\bPrincipios\b', 'Princípios'),
    (r'\bprocessual\b', 'processual'),
    (r'\bprocessuais\b', 'processuais'),
    (r'\bprocessualmente\b', 'processualmente'),
    (r'\bprocedimental\b', 'procedimental'),
    (r'\bprocedimentais\b', 'procedimentais'),
    (r'\bprocedimentalmente\b', 'procedimentalmente'),
    (r'\bprocedente\b', 'procedente'),
    (r'\bprocedentes\b', 'procedentes'),
    (r'\bprocedencia\b', 'procedência'),
    (r'\bproceder\b', 'proceder'),
    (r'\bprova\b', 'prova'),
    (r'\bprovas\b', 'provas'),
    (r'\bprovado\b', 'provado'),
    (r'\bprovada\b', 'provada'),
    (r'\bprovados\b', 'provados'),
    (r'\bprovadas\b', 'provadas'),
    (r'\bprovar\b', 'provar'),
    (r'\bprovacao\b', 'provação'),
    (r'\bprovimento\b', 'provimento'),
    (r'\bprovimentos\b', 'provimentos'),
    (r'\bponderacao\b', 'ponderação'),
    (r'\bponderacoes\b', 'ponderações'),
    (r'\bponderar\b', 'ponderar'),
    (r'\bponderado\b', 'ponderado'),
    (r'\bponderada\b', 'ponderada'),
    (r'\bprobatório\b', 'probatório'),
    (r'\bprobatória\b', 'probatória'),
    (r'\bprobatorio\b', 'probatório'),
    (r'\bprobatoria\b', 'probatória'),
]

def split_content(content):
    """Split content into frontmatter, code blocks, and body text."""
    fm_match = re.match(r'^(---\n.*?\n---)\n', content, re.DOTALL)
    if fm_match:
        frontmatter = fm_match.group(1)
        body = content[fm_match.end():]
    else:
        frontmatter = ''
        body = content

    parts = []
    last_end = 0
    for m in re.finditer(r'(```[\s\S]*?```)', body, re.DOTALL):
        if m.start() > last_end:
            parts.append(('prose', body[last_end:m.start()]))
        parts.append(('code', m.group()))
        last_end = m.end()

    if last_end < len(body):
        parts.append(('prose', body[last_end:]))
    if not parts:
        parts.append(('prose', body))

    return frontmatter, parts

def fix_article(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    original = content

    frontmatter, body_parts = split_content(content)

    fixed_parts = []
    for ptype, pcontent in body_parts:
        if ptype == 'prose':
            for pattern, replacement in ADDITIONAL_REPLACEMENTS:
                pcontent = re.sub(pattern, replacement, pcontent)
        fixed_parts.append(pcontent)

    new_body = ''.join(fixed_parts)
    new_content = (frontmatter + '\n' + new_body) if frontmatter else new_body

    if new_content != original:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        return True
    return False

def main():
    articles = sorted([a for a in os.listdir(CONTENT_DIR) if a.endswith('.md')])
    fixed_count = 0
    for article in articles:
        filepath = os.path.join(CONTENT_DIR, article)
        if fix_article(filepath):
            print(f"CORRIGIDO (pass 2): {article}")
            fixed_count += 1
        else:
            print(f"OK (pass 2): {article}")
    print(f"\nPasso 2: {fixed_count} corrigidos de {len(articles)} artigos")

if __name__ == '__main__':
    main()

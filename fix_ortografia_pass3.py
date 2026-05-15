#!/usr/bin/env python3
"""
Terceira e última passagem de revisão ortográfica.
Corrige todas as palavras restantes que foram perdidas nas passagens anteriores.
"""
import re, os

CONTENT_DIR = os.path.expanduser("~/workspace/vault-canonico/content")

# All remaining unaccented words organized by file
# Format: (search_pattern, replacement)
# Using raw strings to avoid escape issues

REMAINING_FIXES = [

    # === INDEX.MD ===
    (r'\|Bem-vindo', 'Bem-vindo'),  # fix pipe prefix from earlier patch
    (r'\(avaliacao-tecnico-jurídica-etaic\)', '(avaliacao-tecnico-juridica-etaic)'),

    # === ALIMENTOS-COMPENSATORIOS ===
    (r'\banalitico\b', 'analítico'),
    (r'\batomicos\b', 'atômicos'),
    (r'\bantecipacao\b', 'antecipação'),
    (r'\bentao\b', 'então'),
    (r'\bacao\b', 'ação'),
    (r'\bDelimitacao\b', 'Delimitação'),
    (r'\bClassificacao\b', 'Classificação'),
    (r'\bCompensatorios\b', 'Compensatórios'),
    (r'\bProvisoria\b', 'Provisória'),
    (r'\bUrgencia\b', 'Urgência'),
    (r'\bLitispendencia\b', 'Litispendência'),
    (r'\bPrevencao\b', 'Prevenção'),
    (r'\bMa-fe\b', 'Má-fé'),
    (r'\bMa\-fe\b', 'Má-fé'),
    (r'\bgeografico\b', 'geográfico'),
    (r'\bdogmatico\b', 'dogmático'),
    (r'\bmajoritaria\b', 'majoritária'),
    (r'\bParagrafos\b', 'Parágrafos'),
    (r'\bdesproporcao\b', 'desproporção'),
    (r'\bdedicacao\b', 'dedicação'),
    (r'\brenuncia\b', 'renúncia'),
    (r'\bincompativel\b', 'incompatível'),
    (r'\bcorrespondencia\b', 'correspondência'),
    (r'\btensao\b', 'tensão'),
    (r'\bSubsuncao\b', 'Subsunção'),
    (r'\bConcessao\b', 'Concessão'),
    (r'\baplicaveis\b', 'aplicáveis'),
    (r'\birrepetiveis\b', 'irrepetíveis'),
    (r'\bcoativa\b', 'coativa'),
    (r'\btipica\b', 'típica'),
    (r'\bsubsuntiva\b', 'subsuntiva'),
    (r'\bPROVAVEL\b', 'PROVÁVEL'),
    (r'\bfalseavel\b', 'falseável'),
    (r'\bexcepcionalidade\b', 'excepcionalidade'),
    (r'\blitispendencia\b', 'litispendência'),
    (r'\banalisis\b', 'análise'),
    (r'\banalitico\b', 'analítico'),
    (r'\bmajoritaria\b', 'majoritária'),
    (r'\btriade\b', 'tríade'),
    (r'\burgencia\b', 'urgência'),
    (r'\btutela provisoria de urgencia\b', 'tutela provisória de urgência'),
    (r'\burgencia\b', 'urgência'),

    # === INFRACAO-AMBIENTAL ===
    (r'\bocasiao\b', 'ocasião'),
    (r'\bmedio\b', 'médio'),
    (r'\bpersecucao\b', 'persecução'),
    (r'\bsolucao\b', 'solução'),
    (r'\bpropoe\b', 'propõe'),
    (r'\bsecundario\b', 'secundário'),
    (r'\bsecundaria\b', 'secundária'),
    (r'\bregiao\b', 'região'),
    (r'\bsustentavel\b', 'sustentável'),
    (r'\bgestao\b', 'gestão'),
    (r'\bMinisterio\b', 'Ministério'),
    (r'\becossistemica\b', 'ecossistêmica'),
    (r'\bresiliencia\b', 'resiliência'),
    (r'\bARCABOUCO\b', 'ARCABOUÇO'),
    (r'\bJURIDICO\b', 'JURÍDICO'),
    (r'\bDECISAO\b', 'DECISÃO'),
    (r'\bobservancia\b', 'observância'),
    (r'\bquestao\b', 'questão'),
    (r'\bConstituicao\b', 'Constituição'),
    (r'\bimpoe\b', 'impõe'),
    (r'\bsujeitarao\b', 'sujeitarão'),
    (r'\bpunicao\b', 'punição'),
    (r'\becologico\b', 'ecológico'),
    (r'\becologica\b', 'ecológica'),
    (r'\becologicos\b', 'ecológicos'),
    (r'\becologicas\b', 'ecológicas'),
    (r'\bPrevisao\b', 'Previsão'),
    (r'\bEspecifica\b', 'Específica'),
    (r'\bregulamentada\b', 'regulamentada'),
    (r'\bsera\b', 'será'),
    (r'\bpodera\b', 'poderá'),
    (r'\bmaterializacao\b', 'materialização'),
    (r'\bAdministracao\b', 'Administração'),
    (r'\bidonea\b', 'idônea'),
    (r'\bNecessaria\b', 'Necessária'),
    (r'\bopcoes\b', 'opções'),
    (r'\bdisponiveis\b', 'disponíveis'),
    (r'\balcancam\b', 'alcançam'),
    (r'\bbeneficios\b', 'benefícios'),
    (r'\bsacrificios\b', 'sacrifícios'),
    (r'\bInstrucao\b', 'Instrução'),
    (r'\bCRITERIOS\b', 'CRITÉRIOS'),
    (r'\bANALISE\b', 'ANÁLISE'),
    (r'\bTECNICA\b', 'TÉCNICA'),
    (r'\bsolucao\b', 'solução'),
    (r'\blíquido\b', 'líquido'),
    (r'\bgeracao\b', 'geração'),
    (r'\bresiduos\b', 'resíduos'),
    (r'\berosao\b', 'erosão'),
    (r'\bcompactacao\b', 'compactação'),
    (r'\bcenario\b', 'cenário'),
    (r'\becologico\b', 'ecológico'),
    (r'\bsubprincipios\b', 'subprincípios'),
    (r'\bREFERENCIAS\b', 'REFERÊNCIAS'),
    (r'\bConstituicao\b', 'Constituição'),
    (r'\bRepublica\b', 'República'),
    (r'\bDispoe\b', 'Dispõe'),
    (r'\binfracoes\b', 'infrações'),
    (r'\bInstrucao\b', 'Instrução'),
    (r'\bapreciacao\b', 'apreciação'),
    (r'\bTecnicos\b', 'Técnicos'),
    (r'\bINTRODUCAO\b', 'INTRODUÇÃO'),
    (r'\bCONTEXTO\b', 'CONTEXTO'),
    (r'\bQUESTAO\b', 'QUESTÃO'),
    (r'\bPREMISSAS\b', 'PREMISSAS'),
    (r'\bOBJETIVO\b', 'OBJETIVO'),
    (r'\banalisis\b', 'análise'),

    # === ANALISE-ECOSSISTEMA ===
    (r'\bgestacao\b', 'gestação'),
    (r'\bconstruido\b', 'construído'),
    (r'\bconstruidos\b', 'construídos'),
    (r'\bpeticao\b', 'petição'),

    # === INSIGHTS-ESTRATEGICOS ===
    (r'\bmaturacao\b', 'maturação'),
    (r'\bconfiguracao\b', 'configuração'),
    (r'\bconfiguracao\b', 'configuração'),
    (r'\bautomatico\b', 'automático'),
    (r'\bautomatica\b', 'automática'),
    (r'\btemplate\b', 'template'),
    (r'\bpeca\b', 'peça'),
    (r'\bpecas\b', 'peças'),
    (r'\bprincipios\b', 'princípios'),

    # More general words
    (r'\bpublica\b', 'pública'),
    (r'\bPublica\b', 'Pública'),
    (r'\bpublico\b', 'público'),
    (r'\bPublico\b', 'Público'),
    (r'\binvestigada\b', 'investigada'),
    (r'\bseguranca\b', 'segurança'),
    (r'\bSeguranca\b', 'Segurança'),
    (r'\bparticipacao\b', 'participação'),

    # From the sections
    (r'\breferencias\b', 'referências'),
    (r'\bReferencias\b', 'Referências'),
    (r'\bconclusoes\b', 'conclusões'),
    (r'\banalisis\b', 'análise'),
    (r'\banalises\b', 'análises'),
    (r'\bepistemologica\b', 'epistemológica'),
    (r'\bepistemologico\b', 'epistemológico'),
    (r'\bmetodologico\b', 'metodológico'),
    (r'\bmetodologica\b', 'metodológica'),
    (r'\bcientifico\b', 'científico'),
    (r'\bcientifica\b', 'científica'),
    (r'\bcientificos\b', 'científicos'),
    (r'\bcientificas\b', 'científicas'),
    (r'\bcognicao\b', 'cognição'),
    (r'\bdesacoplado\b', 'desacoplado'),
    (r'\bforca\b', 'força'),

    # === PARTILHA ===
    (r'\bcomunicabilidade\b', 'comunicabilidade'),  # already correct
    (r'\bjurisprudencia\b', 'jurisprudência'),

    # === PRIMAZIA ===
    (r'\bimprescritivel\b', 'imprescritível'),
    (r'\bimprescritiveis\b', 'imprescritíveis'),
    (r'\bteleologia\b', 'teleologia'),
    (r'\bcogentes\b', 'cogentes'),

    # Final touches
    (r'\bcarater\b', 'caráter'),
    (r'\bCarater\b', 'Caráter'),
    (r'\bnecessidade\b', 'necessidade'),  # already correct
    (r'\bobservancia\b', 'observância'),
    (r'\bcompetencias\b', 'competências'),
    (r'\bcompetencias\b', 'competências'),
    (r'\bcompetencias\b', 'competências'),
]

def split_content(content):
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
            for pattern, replacement in REMAINING_FIXES:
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
            print(f"CORRIGIDO (pass 3): {article}")
            fixed_count += 1
        else:
            print(f"OK (pass 3): {article}")
    print(f"\nPasso 3: {fixed_count} corrigidos de {len(articles)} artigos")

if __name__ == '__main__':
    main()

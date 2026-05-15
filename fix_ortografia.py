#!/usr/bin/env python3
"""
Script de revisão ortográfica para os 11 artigos do vault-canonico.
Corrige acentos, cedilhas e pontuação em pt-BR, preservando frontmatter e code blocks.
"""
import re
import os

CONTENT_DIR = os.path.expanduser("~/workspace/vault-canonico/content")

# Mapeamento de palavras sem acento -> com acento (pt-BR)
WORD_REPLACEMENTS = {
    # === CEDILHA + TIL (ção) ===
    "infracao": "infração",
    "Infracao": "Infração",
    "reparacao": "reparação",
    "Reparacao": "Reparação",
    "avaliacao": "avaliação",
    "Avaliacao": "Avaliação",
    "situacao": "situação",
    "atuacao": "atuação",
    "classificacao": "classificação",
    "consolidacao": "consolidação",
    "automacao": "automação",
    "organizacao": "organização",
    "fundamentacao": "fundamentação",
    "legislacao": "legislação",
    "aplicacao": "aplicação",
    "protecao": "proteção",
    "obrigacao": "obrigação",
    "definicao": "definição",
    "producao": "produção",
    "participacao": "participação",
    "conclusao": "conclusão",
    "Conclusao": "Conclusão",
    "decisao": "decisão",
    "execucao": "execução",
    "disposicao": "disposição",
    "recomendacao": "recomendação",
    "integracao": "integração",
    "documentacao": "documentação",
    "administracao": "administração",
    "comunicacao": "comunicação",
    "construcao": "construção",
    "informacao": "informação",
    "intervencao": "intervenção",
    "excecao": "exceção",
    "adocao": "adoção",
    "reuniao": "reunião",
    "pretensao": "pretensão",
    "intencao": "intenção",
    "concessao": "concessão",
    "transicao": "transição",
    "regulamentacao": "regulamentação",
    "manifestacao": "manifestação",
    "transformacao": "transformação",
    "justificacao": "justificação",
    "qualificacao": "qualificação",
    "identificacao": "identificação",
    "verificacao": "verificação",
    "simplificacao": "simplificação",
    "comprovacao": "comprovação",
    "criacao": "criação",
    "alteracao": "alteração",
    "destinacao": "destinação",
    "preservacao": "preservação",
    "fiscalizacao": "fiscalização",
    "regularizacao": "regularização",
    "centralizacao": "centralização",
    "exploracao": "exploração",
    "implantacao": "implantação",
    "implementacao": "implementação",
    "conciliacao": "conciliação",
    "contratacao": "contratação",
    "elaboracao": "elaboração",
    "formalizacao": "formalização",
    "formacao": "formação",
    "recuperacao": "recuperação",
    "Recuperacao": "Recuperação",
    "demolicao": "demolição",
    "Demolicao": "Demolição",
    "sancao": "sanção",
    "sancoes": "sanções",
    "ponderacao": "ponderação",
    "liquidacao": "liquidação",
    "reparacoes": "reparações",
    "mencoes": "menções",
    "avaliacoes": "avaliações",
    "reabilitacao": "reabilitação",
    "capacitacao": "capacitação",
    "inovacao": "inovação",
    "operacao": "operação",
    "orientacao": "orientação",
    "otimizacao": "otimização",
    "padronizacao": "padronização",
    "modificacao": "modificação",
    "normatizacao": "normatização",
    "negociacao": "negociação",
    "notificacao": "notificação",
    "remocao": "remoção",
    "relacao": "relação",
    "reproducao": "reprodução",
    "restauracao": "restauração",
    "restituicao": "restituição",
    "retencao": "retenção",
    "revisao": "revisão",
    "sinalizacao": "sinalização",
    "sustentacao": "sustentação",
    "tipificacao": "tipificação",
    "tramitacao": "tramitação",
    "transcricao": "transcrição",
    "unificacao": "unificação",
    "utilizacao": "utilização",
    "validacao": "validação",
    "valorizacao": "valorização",
    "violacao": "violação",
    "vinculacao": "vinculação",
    "edificacao": "edificação",
    "edificacoes": "edificações",
    "vegetacao": "vegetação",
    "supressao": "supressão",
    "regeneracao": "regeneração",
    "conservacao": "conservação",
    "apresentacao": "apresentação",
    "consideracao": "consideração",
    "consideracoes": "considerações",
    "contribuicao": "contribuição",
    "convencao": "convenção",
    "determinacao": "determinação",
    "determinacoes": "determinações",
    "discussao": "discussão",
    "disponibilizacao": "disponibilização",
    "distribuicao": "distribuição",
    "divisao": "divisão",
    "divulgacao": "divulgação",
    "edicao": "edição",
    "evolucao": "evolução",
    "excecoes": "exceções",
    "exclusao": "exclusão",
    "explicacao": "explicação",
    "exposicao": "exposição",
    "extensao": "extensão",
    "fabricacao": "fabricação",
    "federacao": "federação",
    "fixacao": "fixação",
    "formulacao": "formulação",
    "fundacao": "fundação",
    "geracao": "geração",
    "instrucao": "instrução",
    "interacao": "interação",
    "interpretacao": "interpretação",
    "introducao": "introdução",
    "Introducao": "Introdução",
    "limitacao": "limitação",
    "localizacao": "localização",
    "manutencao": "manutenção",
    "Manutencao": "Manutenção",
    "mencao": "menção",
    "migracao": "migração",
    "mobilizacao": "mobilização",
    "modernizacao": "modernização",
    "motivacao": "motivação",
    "movimentacao": "movimentação",
    "nomeacao": "nomeação",
    "nutricao": "nutrição",
    "observacao": "observação",
    "obstrucao": "obstrução",
    "ocupacao": "ocupação",
    "opiniao": "opinião",
    "opcao": "opção",
    "ordenacao": "ordenação",
    "tradicao": "tradição",
    "transacao": "transação",
    "uniao": "união",
    "Uniao": "União",
    "variacao": "variação",
    "versao": "versão",
    "vocacao": "vocação",
    "estruturacao": "estruturação",
    "complexidade": "complexidade",
    "inspecao": "inspeção",
    "representacao": "representação",
    "mencionado": "mencionado",
    "estruturado": "estruturado",
    "publicacao": "publicação",
    "delimitacao": "delimitação",
    "comprovacao": "comprovação",
    "proposicao": "proposição",
    "proposicoes": "proposições",
    "disposicoes": "disposições",
    "condicoes": "condições",
    "situacoes": "situações",
    "remuneracao": "remuneração",
    
    # === -ões ===
    "disposicoes": "disposições",
    "condicoes": "condições",
    "proposicoes": "proposições",
    "situacoes": "situações",
    "infracao": "infração",
    "reparacoes": "reparações",
    "avaliacoes": "avaliações",
    "decisoes": "decisões",
    "conclusoes": "conclusões",
    "edicoes": "edições",
    "alteracoes": "alterações",
    "condicoes": "condições",
    "proporcoes": "proporções",
    
    # === -ância / -ência / -ência ===
    "relevancia": "relevância",
    "instancia": "instância",
    "subsistencia": "subsistência",
    "jurisprudencia": "jurisprudência",
    "Jurisprudencia": "Jurisprudência",
    "consequencia": "consequência",
    "permanencia": "permanência",
    "essencia": "essência",
    "ciencia": "ciência",
    "Ciencia": "Ciência",
    "diferenca": "diferença",
    "presenca": "presença",
    "ausencia": "ausência",
    "concorrencia": "concorrência",
    "ocorrencia": "ocorrência",
    "conveniencia": "conveniência",
    "experiencia": "experiência",
    "audiencia": "audiência",
    "reverencia": "reverência",
    "competencia": "competência",
    "competencias": "competências",
    "deficiencia": "deficiência",
    "eficiencia": "eficiência",
    "Eficiencia": "Eficiência",
    "transparencia": "transparência",
    "Transparencia": "Transparência",
    "tolerancia": "tolerância",
    "compreensao": "compreensão",
    "dimensao": "dimensão",
    "dimensoes": "dimensões",
    "expressao": "expressão",
    "profissao": "profissão",
    "transferencia": "transferência",
    "fluencia": "fluência",
    "frequencia": "frequência",
    "interferencia": "interferência",
    "irrelevancia": "irrelevância",
    "vigencias": "vigências",
    "ocorrencias": "ocorrências",
    "procedencia": "procedência",
    "pretensao": "pretensão",
    "suspensao": "suspensão",
    
    # === -é- acute accent (oxitonas e paroxitonas) ===
    "analise": "análise",
    "Analise": "Análise",
    "periodo": "período",
    "Periodo": "Período",
    "epoca": "época",
    "Epoca": "Época",
    "juridico": "jurídico",
    "Juridico": "Jurídico",
    "juridica": "jurídica",
    "Juridica": "Jurídica",
    "juridicas": "jurídicas",
    "repositorio": "repositório",
    "repositorios": "repositórios",
    "estrategico": "estratégico",
    "estrategicos": "estratégicos",
    "estrategica": "estratégica",
    "Estrategicos": "Estratégicos",
    "publico": "público",
    "publica": "pública",
    "Publica": "Pública",
    "publicos": "públicos",
    "ultimo": "último",
    "ultimos": "últimos",
    "Ultimos": "Últimos",
    "criterio": "critério",
    "criterios": "critérios",
    "Criterios": "Critérios",
    "especifico": "específico",
    "especificos": "específicos",
    "especifica": "específica",
    "discricionario": "discricionário",
    "discricionaria": "discricionária",
    "reparatoria": "reparatória",
    "reparatorio": "reparatório",
    "obrigatorio": "obrigatório",
    "obrigatoria": "obrigatória",
    "compulsorio": "compulsório",
    "compulsoria": "compulsória",
    "contrario": "contrário",
    "contraria": "contrária",
    "necessario": "necessário",
    "necessaria": "necessária",
    "necessarios": "necessários",
    "necessarias": "necessárias",
    "complementar": "complementar",
    "complementares": "complementares",
    "contrarias": "contrárias",
    "contrarios": "contrários",
    
    # === Circunflexo (^) ===
    "tres": "três",
    "Tres": "Três",
    "estagio": "estágio",
    "estagios": "estágios",
    "tematica": "temática",
    "tematico": "temático",
    "conteudo": "conteúdo",
    "Conteudo": "Conteúdo",
    "recem": "recém",
    "metodo": "método",
    "metodos": "métodos",
    "excelencia": "excelência",
    "genero": "gênero",
    "fenomeno": "fenômeno",
    "proprio": "próprio",
    "propria": "própria",
    "proprios": "próprios",
    "proprias": "próprias",
    
    # === Acento agudo em paroxitonas ===
    "inicio": "início",
    "Inicio": "Início",
    "serie": "série",
    "Serie": "Série",
    "materia": "matéria",
    "Materia": "Matéria",
    "conveniencia": "conveniência",
    "especie": "espécie",
    "Especie": "Espécie",
    "especies": "espécies",
    "consciencia": "consciência",
    "Consciencia": "Consciência",
    "silencio": "silêncio",
    "comercio": "comércio",
    "exercicio": "exercício",
    "Exercicio": "Exercício",
    "beneficio": "benefício",
    "Beneficio": "Benefício",
    "prejuizo": "prejuízo",
    "Prejuizo": "Prejuízo",
    "veiculo": "veículo",
    "proximo": "próximo",
    "proxima": "próxima",
    "Proximo": "Próximo",
    "proximos": "próximos",
    "academico": "acadêmico",
    "academica": "acadêmica",
    "orgao": "órgão",
    "Orgao": "Órgão",
    "orgaos": "órgãos",
    "municipio": "município",
    "Municipio": "Município",
    "municipios": "municípios",
    "imovel": "imóvel",
    "Imovel": "Imóvel",
    "imoveis": "imóveis",
    "chale": "chalé",
    "Chale": "Chalé",
    "area": "área",
    "Area": "Área",
    "areas": "áreas",
    "liquido": "líquido",
    "liquida": "líquida",
    "liquidos": "líquidos",
    "proprietaria": "proprietária",
    "Proprietaria": "Proprietária",
    "proprietario": "proprietário",
    "curriculo": "currículo",
    "instituicao": "instituição",
    "instituicoes": "instituições",
    "Instituicao": "Instituição",
    "sumario": "sumário",
    "Sumario": "Sumário",
    "adversario": "adversário",
    "paragrafo": "parágrafo",
    "Paragrafo": "Parágrafo",
    "paragrafos": "parágrafos",
    "niveis": "níveis",
    "Niveis": "Níveis",
    "indice": "índice",
    "Indice": "Índice",
    "maximo": "máximo",
    "maxima": "máxima",
    "minima": "mínima",
    "minimo": "mínimo",
    "logica": "lógica",
    "Logica": "Lógica",
    "logico": "lógico",
    "tecnica": "técnica",
    "tecnico": "técnico",
    "Tecnico": "Técnico",
    "tecnicos": "técnicos",
    "tecnicas": "técnicas",
    "Tecnica": "Técnica",
    "sintese": "síntese",
    "Sintese": "Síntese",
    "pratica": "prática",
    "Pratica": "Prática",
    "pratico": "prático",
    "Pratico": "Prático",
    "praticas": "práticas",
    "previa": "prévia",
    "previo": "prévio",
    "ambito": "âmbito",
    "Ambito": "Âmbito",
    "fatica": "fática",
    "fatico": "fático",
    "autuacao": "autuação",
    
    # === Palavras agudas / oxitonas ===
    "voce": "você",
    "Voce": "Você",
    "ate": "até",
    "Ate": "Até",
    "porem": "porém",
    "Porem": "Porém",
    "tambem": "também",
    "Tambem": "Também",
    "impossivel": "impossível",
    
    # === -vel words (acento agudo) ===
    "viavel": "viável",
    "inviavel": "inviável",
    "Viavel": "Viável",
    "possivel": "possível",
    "Possivel": "Possível",
    "impossivel": "impossível",
    "compativeis": "compatíveis",
    "viaveis": "viáveis",
    "possiveis": "possíveis",
    "responsavel": "responsável",
    "Responsavel": "Responsável",
    "responsaveis": "responsáveis",
    "razoavel": "razoável",
    "Razoavel": "Razoável",
    "notavel": "notável",
    "admissivel": "admissível",
    "inadmissivel": "inadmissível",
    "reversivel": "reversível",
    "irreversivel": "irreversível",
    "Irreversivel": "Irreversível",
    "reversiveis": "reversíveis",
    "irreversiveis": "irreversíveis",
    "incompativeis": "incompatíveis",
    "indispensavel": "indispensável",
    "justicavel": "justiciável",
    "insuprimivel": "insuprimível",
    
    # === Direito de Família ===
    "divorcio": "divórcio",
    "Divorcio": "Divórcio",
    "familia": "família",
    "Familia": "Família",
    "ma-fe": "má-fé",
    "litigancia": "litigância",
    "Litigancia": "Litigância",
    "litigioso": "litigioso",
    "litigiosa": "litigiosa",
    
    # === Misc ===
    "ecossistema": "ecossistema",
    "laboratorio": "laboratório",
    "Laboratorio": "Laboratório",
    "periodicamente": "periodicamente",
    "justica": "justiça",
    "Justica": "Justiça",
    "licenca": "licença",
    "escritorio": "escritório",
    "Escritorio": "Escritório",
    "escritorios": "escritórios",
    "estagiario": "estagiário",
    "estagiarios": "estagiários",
    "carater": "caráter",
    "indole": "índole",
    "dinamica": "dinâmica",
    "dinamico": "dinâmico",
    "organico": "orgânico",
    "organica": "orgânica",
    "procedimento": "procedimento",
    "procedimentos": "procedimentos",
    "vinculo": "vínculo",
    "universitario": "universitário",
    "versao": "versão",
    "sessao": "sessão",
    "senso": "senso",
    "estritamente": "estritamente",
    "juridicamente": "juridicamente",
    "discricionariedade": "discricionariedade",
    "vinculante": "vinculante",
    "vinculado": "vinculado",
    "vinculada": "vinculada",
    "vinculadas": "vinculadas",
    "vinculados": "vinculados",
    "subsuntiva": "subsuntiva",
    "decorrente": "decorrente",
    "decorrentes": "decorrentes",
    "subsidiario": "subsidiário",
    "subsidiaria": "subsidiária",
    "subsidiarias": "subsidiárias",
    "indevida": "indevida",
    "indevido": "indevido",
    "legal": "legal",
    "legalidade": "legalidade",
    "legitimidade": "legitimidade",
    "paralelo": "paralelo",
    "paralela": "paralela",
    "vinculativa": "vinculativa",
    
    # Nouns ending in -gem
    "vantagem": "vantagem",
    "desvantagem": "desvantagem",
    "desvantagens": "desvantagens",
    
    # Punctuation fixes near em dashes
    "-- ": "— ",
    "--": "—",
    
    # Specific article content fixes
    "paulista": "paulista",
    "paulistas": "paulistas",
    "paulistano": "paulistano",
    "saude": "saúde",
    "correlacao": "correlação",
    "contradicao": "contradição",
    "contraditorio": "contraditório",
    "contraditoria": "contraditória",
    "contraditorias": "contraditórias",
    "consubstanciada": "consubstanciada",
    "consubstanciado": "consubstanciado",
    "consubstanciadas": "consubstanciadas",
    "consubstanciados": "consubstanciados",
    "degradada": "degradada",
    "degradado": "degradado",
    "degradadas": "degradadas",
    "sob": "sob",
    "sobre": "sobre",
    "sujeito": "sujeito",
    "sujeitos": "sujeitos",
    "sujeita": "sujeita",
    "sujeitas": "sujeitas",
}

# Words that should NOT be modified (false positives)
SKIP_PATTERNS = [
    r'```[\s\S]*?```',  # code blocks
    r'^\s*\|.*\|.*\|$',  # markdown table rows (preserve content)
    r'^\s*[\-\*]\s',  # list items
]

# Sort by length descending so longer matches come first
SORTED_REPLACEMENTS = sorted(WORD_REPLACEMENTS.items(), key=lambda x: -len(x[0]))

def replace_words(text, word_map):
    """Replace words preserving case sensitivity with word boundaries."""
    result = text
    for old, new in word_map:
        result = re.sub(r'\b' + re.escape(old) + r'\b', new, result)
    return result

def split_content(content):
    """Split content into frontmatter, code blocks, and body text."""
    # Extract frontmatter (delimiter: --- at start of file)
    fm_match = re.match(r'^(---\n.*?\n---)\n', content, re.DOTALL)
    if fm_match:
        frontmatter = fm_match.group(1)
        body = content[fm_match.end():]
    else:
        frontmatter = ''
        body = content
    
    # Split body into code blocks and prose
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
    """Fix orthography in a single article file."""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original = content
    
    frontmatter, body_parts = split_content(content)
    
    fixed_parts = []
    for ptype, pcontent in body_parts:
        if ptype == 'prose':
            new_content = replace_words(pcontent, SORTED_REPLACEMENTS)
            fixed_parts.append(new_content)
        else:
            fixed_parts.append(pcontent)
    
    new_body = ''.join(fixed_parts)
    
    if frontmatter:
        new_content = frontmatter + '\n' + new_body
    else:
        new_content = new_body
    
    # Fix markdown tables (replace '--' not inside tables)
    if new_content != original:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        return True
    
    return False

def main():
    articles = sorted([a for a in os.listdir(CONTENT_DIR) if a.endswith('.md')])
    fixed_count = 0
    unchanged_count = 0
    
    for article in articles:
        filepath = os.path.join(CONTENT_DIR, article)
        if fix_article(filepath):
            print(f"CORRIGIDO: {article}")
            fixed_count += 1
        else:
            print(f"OK (inalterado): {article}")
            unchanged_count += 1
    
    print(f"\nResumo: {fixed_count} corrigidos, {unchanged_count} inalterados de {len(articles)} artigos")

if __name__ == '__main__':
    main()

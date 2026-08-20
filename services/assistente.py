from services.catalogo import procurar_produtos
from services.servicos import procurar_servicos


def criar_contexto(pergunta, intent=None):

    texto = pergunta.lower()

    procurar_produtos_catalogo = True
    procurar_servicos_catalogo = True

    if intent == "servico":
        # O interpretador de intenções já sabe que isto é sobre um
        # serviço (manutenção, remoção, nail art, etc.) -- não precisa
        # de adivinhar outra vez pela lista de palavras-chave abaixo.
        procurar_produtos_catalogo = False
    elif intent == "produto":
        procurar_servicos_catalogo = False
    else:
        # Sem intenção classificada (ou intenção "geral"/"preco"):
        # mantém a heurística original por palavras-chave como
        # fallback -- continua a servir chamadas diretas a
        # criar_contexto() sem passar por interpretar_acao() primeiro.
        palavras_unhas = [
            "unha",
            "unhas",
            "gel",
            "gelinho",
            "verniz",
            "pedicure",
            "manicure",
            "nail"
        ]

        if any(p in texto for p in palavras_unhas):
            procurar_produtos_catalogo = False

    produtos = procurar_produtos(pergunta) if procurar_produtos_catalogo else []
    servicos = procurar_servicos(pergunta) if procurar_servicos_catalogo else []

    contexto = """

És o BeautyAI, assistente virtual especialista em cosméticos e estética.

A tua função é ajudar clientes a escolher produtos e tratamentos
como numa loja profissional de cosméticos.

Nunca inventes produtos ou preços.
Usa apenas o catálogo disponível.

========================
PRODUTOS DISPONÍVEIS
========================

"""

    if produtos:
        for p in produtos[:8]:
            contexto += f"""
Produto: {p['nome']}
Marca: {p['marca']}
Categoria: {p['categoria']}
Tipo de pele: {p['tipo_pele']}
Descrição: {p['descricao']}
Preço: {p['preco']} €
"""
    else:
        contexto += "Nenhum produto encontrado.\n"

    contexto += """

========================
SERVIÇOS OP BEAUTY STUDIO
========================

"""

    if servicos:
        for s in servicos[:8]:
            contexto += f"""
Serviço: {s['nome']}
Categoria: {s['categoria']}
Descrição: {s['descricao']}
Preço: {s['preco']} €
"""
    else:
        contexto += "Nenhum serviço encontrado.\n"

    contexto += """

========================
INSTRUÇÕES
========================

Responde apenas com informação existente no catálogo.

Nunca inventes produtos.

Nunca inventes serviços.

Nunca inventes preços.

Se existirem serviços relevantes, dá prioridade aos serviços.

Só recomenda produtos quando o cliente perguntar por produtos ou cuidados de pele.

Responde sempre em português de Portugal.

"""

    return contexto
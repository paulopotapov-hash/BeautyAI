from pesquisa_semantica import pesquisar


def procurar_servicos(pergunta):

    return pesquisar(
        pergunta,
        "servico",
        limite=8
    )
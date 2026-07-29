from pesquisa_semantica import pesquisar


def procurar_produtos(pergunta):

    return pesquisar(
        pergunta,
        "produto",
        limite=8
    )
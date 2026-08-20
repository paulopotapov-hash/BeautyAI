from unittest.mock import patch

from services.assistente import criar_contexto

PRODUTO_EXEMPLO = {
    "nome": "Sérum Hidratante",
    "marca": "MarcaX",
    "categoria": "Skincare",
    "tipo_pele": "Seca",
    "descricao": "Hidratação profunda",
    "preco": "25.0",
}

SERVICO_EXEMPLO = {
    "nome": "Manutenção Gel",
    "categoria": "Unhas",
    "descricao": "Manutenção de unhas de gel",
    "preco": "20.0",
}


@patch("services.assistente.procurar_servicos")
@patch("services.assistente.procurar_produtos")
def test_intent_servico_no_pesquisa_apenas_servicos(mock_produtos, mock_servicos):
    mock_produtos.return_value = [PRODUTO_EXEMPLO]
    mock_servicos.return_value = [SERVICO_EXEMPLO]

    criar_contexto("e a manutenção?", intent="servico")

    mock_servicos.assert_called_once()
    mock_produtos.assert_not_called()  # a intenção já garante que não é sobre produtos


@patch("services.assistente.procurar_servicos")
@patch("services.assistente.procurar_produtos")
def test_intent_produto_nao_pesquisa_servicos(mock_produtos, mock_servicos):
    mock_produtos.return_value = [PRODUTO_EXEMPLO]
    mock_servicos.return_value = [SERVICO_EXEMPLO]

    criar_contexto("têm algum sérum?", intent="produto")

    mock_produtos.assert_called_once()
    mock_servicos.assert_not_called()


@patch("services.assistente.procurar_servicos")
@patch("services.assistente.procurar_produtos")
def test_sem_intent_usa_heuristica_de_palavras_unhas(mock_produtos, mock_servicos):
    # Fallback original preservado para chamadas sem intent explícito.
    mock_produtos.return_value = []
    mock_servicos.return_value = [SERVICO_EXEMPLO]

    criar_contexto("quero fazer unhas de gel")

    mock_produtos.assert_not_called()
    mock_servicos.assert_called_once()


@patch("services.assistente.procurar_servicos")
@patch("services.assistente.procurar_produtos")
def test_sem_intent_e_sem_palavra_unha_pesquisa_ambos(mock_produtos, mock_servicos):
    mock_produtos.return_value = [PRODUTO_EXEMPLO]
    mock_servicos.return_value = [SERVICO_EXEMPLO]

    criar_contexto("o que recomendam para pele seca?")

    mock_produtos.assert_called_once()
    mock_servicos.assert_called_once()


@patch("services.assistente.procurar_servicos")
@patch("services.assistente.procurar_produtos")
def test_contexto_inclui_dados_do_produto_encontrado(mock_produtos, mock_servicos):
    mock_produtos.return_value = [PRODUTO_EXEMPLO]
    mock_servicos.return_value = []

    contexto = criar_contexto("sérum para pele seca", intent="produto")

    assert "Sérum Hidratante" in contexto
    assert "25.0" in contexto


@patch("services.assistente.procurar_servicos")
@patch("services.assistente.procurar_produtos")
def test_contexto_indica_quando_nao_ha_resultados(mock_produtos, mock_servicos):
    mock_produtos.return_value = []
    mock_servicos.return_value = []

    contexto = criar_contexto("algo muito específico", intent="produto")

    assert "Nenhum produto encontrado" in contexto

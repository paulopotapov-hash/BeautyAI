from unittest.mock import patch

import services.chatbot as chatbot


def setup_function():
    # Cada teste começa com sessões limpas -- o dict de sessões vive ao
    # nível do módulo (necessário para persistir entre chamadas de
    # responder() dentro da mesma sessão), por isso é preciso reiniciá-lo
    # explicitamente entre testes para não vazarem estado uns para os outros.
    chatbot._sessoes.clear()


@patch("services.chatbot.client")
@patch("services.chatbot.criar_contexto")
def test_responder_chama_o_llm_para_pergunta_normal(mock_criar_contexto, mock_client):
    mock_criar_contexto.return_value = "contexto de teste"
    mock_client.generate_content.return_value = "Resposta do assistente"

    resposta = chatbot.responder("Que produtos têm para pele seca?")

    assert resposta == "Resposta do assistente"
    mock_client.generate_content.assert_called_once()


@patch("services.chatbot.client")
def test_responder_intercepta_marcacao_sem_chamar_o_llm(mock_client):
    resposta = chatbot.responder("Quero marcar uma sessão")

    assert resposta == chatbot.MENSAGEM_MARCACAO
    mock_client.generate_content.assert_not_called()  # nem sequer chega a chamar o modelo


@patch("services.chatbot.client")
def test_sessoes_diferentes_tem_historico_isolado(mock_client):
    mock_client.generate_content.return_value = "ok"

    chatbot.responder("Olá, sou a Ana", session_id="cliente-a")
    chatbot.responder("Olá, sou o Bruno", session_id="cliente-b")

    assert chatbot._sessoes["cliente-a"][0] == "Olá, sou a Ana"
    assert chatbot._sessoes["cliente-b"][0] == "Olá, sou o Bruno"
    # Confirma que não há vazamento entre sessões -- o bug que este
    # teste existe para prevenir.
    assert "Olá, sou o Bruno" not in chatbot._sessoes["cliente-a"]


@patch("services.chatbot.client")
def test_mesma_sessao_acumula_historico(mock_client):
    mock_client.generate_content.return_value = "ok"

    chatbot.responder("Primeira pergunta", session_id="cliente-a")
    chatbot.responder("Segunda pergunta", session_id="cliente-a")

    assert len(chatbot._sessoes["cliente-a"]) == 4  # 2 perguntas + 2 respostas


@patch("services.chatbot.client")
def test_historico_e_limitado_a_12_entradas(mock_client):
    mock_client.generate_content.return_value = "ok"

    for i in range(10):
        chatbot.responder(f"Pergunta {i}", session_id="cliente-a")

    assert len(chatbot._sessoes["cliente-a"]) == 12


@patch("services.chatbot.client")
def test_sessao_default_mantem_comportamento_original_para_cli(mock_client):
    mock_client.generate_content.return_value = "ok"

    chatbot.responder("Pergunta sem session_id explícito")

    assert "default" in chatbot._sessoes

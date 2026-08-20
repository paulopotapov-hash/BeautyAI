from unittest.mock import patch

from services.servicos import procurar_servicos


@patch("services.servicos.pesquisar")
def test_procurar_servicos_delega_a_pesquisa_semantica_com_tipo_correto(mock_pesquisar):
    mock_pesquisar.return_value = [{"nome": "Manutenção Gel"}]

    resultado = procurar_servicos("manutenção")

    mock_pesquisar.assert_called_once_with("manutenção", "servico", limite=8)
    assert resultado == [{"nome": "Manutenção Gel"}]


@patch("services.servicos.pesquisar")
def test_procurar_servicos_devolve_lista_vazia_sem_resultados(mock_pesquisar):
    mock_pesquisar.return_value = []
    assert procurar_servicos("algo inexistente") == []

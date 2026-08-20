from unittest.mock import patch

from services.catalogo import procurar_produtos


@patch("services.catalogo.pesquisar")
def test_procurar_produtos_delega_a_pesquisa_semantica_com_tipo_correto(mock_pesquisar):
    mock_pesquisar.return_value = [{"nome": "Produto X"}]

    resultado = procurar_produtos("hidratante")

    mock_pesquisar.assert_called_once_with("hidratante", "produto", limite=8)
    assert resultado == [{"nome": "Produto X"}]


@patch("services.catalogo.pesquisar")
def test_procurar_produtos_devolve_lista_vazia_sem_resultados(mock_pesquisar):
    mock_pesquisar.return_value = []
    assert procurar_produtos("algo inexistente") == []

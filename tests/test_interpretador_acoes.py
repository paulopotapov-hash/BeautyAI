from services.interpretador_acoes import interpretar_acao


def test_classifica_intencao_de_marcacao():
    assert interpretar_acao("Quero marcar uma sessão") == "marcacao"
    assert interpretar_acao("Posso agendar para amanhã?") == "marcacao"
    assert interpretar_acao("gostava de reservar um horário") == "marcacao"


def test_classifica_intencao_de_preco():
    assert interpretar_acao("Quanto custa a limpeza de pele?") == "preco"
    assert interpretar_acao("Qual é o preço do sérum?") == "preco"
    assert interpretar_acao("quanto é?") == "preco"


def test_classifica_intencao_de_servico():
    assert interpretar_acao("E a manutenção das unhas de gel?") == "servico"
    assert interpretar_acao("Quero fazer nail art") == "servico"
    assert interpretar_acao("E a remoção?") == "servico"


def test_classifica_intencao_de_produto():
    assert interpretar_acao("Têm algum sérum para pele oleosa?") == "produto"
    assert interpretar_acao("Procuro um creme hidratante") == "produto"
    assert interpretar_acao("qual protetor solar recomendam?") == "produto"


def test_classifica_como_geral_quando_nao_ha_palavra_chave():
    assert interpretar_acao("Olá, bom dia") == "geral"
    assert interpretar_acao("Obrigado pela ajuda") == "geral"


def test_marcacao_tem_prioridade_sobre_outras_palavras_chave():
    # "quero marcar" contém potencialmente termos ambíguos, mas a
    # intenção de marcação deve ganhar sempre que presente.
    assert interpretar_acao("Quero marcar a manutenção das unhas") == "marcacao"


def test_classificacao_e_insensivel_a_maiusculas():
    assert interpretar_acao("QUERO MARCAR") == "marcacao"
    assert interpretar_acao("Quanto CUSTA?") == "preco"

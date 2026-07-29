def interpretar_acao(pergunta):

    texto = pergunta.lower()

    # Marcação
    if any(palavra in texto for palavra in [
        "marcar",
        "agendar",
        "reservar",
        "quero marcar",
        "quero agendar"
    ]):
        return "marcacao"


    # Preços
    if any(palavra in texto for palavra in [
        "quanto custa",
        "preço",
        "valor",
        "quanto é",
        "custar"
    ]):
        return "preco"


    # Continuação de serviços
    if any(palavra in texto for palavra in [
        "manutenção",
        "manutencao",
        "remoção",
        "remocao",
        "nail art",
        "gel"
    ]):
        return "servico"


    # Produtos skincare
    if any(palavra in texto for palavra in [
        "produto",
        "sérum",
        "serum",
        "creme",
        "gel de limpeza",
        "hidratante",
        "protetor"
    ]):
        return "produto"


    return "geral"
from services.chatbot import responder

while True:

    pergunta = input("\nCliente: ")

    if pergunta.lower() == "sair":
        break

    resposta = responder(pergunta)

    print("\nBeautyAI:\n")
    print(resposta)
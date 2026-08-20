from app.client import client
from services.assistente import criar_contexto
from services.interpretador_acoes import interpretar_acao

# Histórico por sessão, não uma lista global partilhada por todos os
# clientes do processo. A versão anterior usava uma única lista ao
# nível do módulo: se este código alguma vez servir mais do que um
# utilizador em simultâneo (a própria secção "Trabalho futuro" do
# README menciona Interface Web e API REST), a conversa de um cliente
# vazava para o histórico de outro. `session_id="default"` mantém o
# comportamento exato de antes para quem usa isto via main.py (CLI de
# um único utilizador), sem quebrar nada.
_sessoes: dict[str, list[str]] = {}

MENSAGEM_MARCACAO = (
    "Neste momento não consigo efetuar marcações diretamente, mas posso "
    "fornecer todas as informações sobre o serviço. Para marcar deverá "
    "contactar diretamente a OP Beauty Studio."
)


def responder(pergunta, session_id="default"):

    historico = _sessoes.setdefault(session_id, [])

    # Guarda apenas a mensagem limpa do cliente
    historico.append(pergunta)

    intent = interpretar_acao(pergunta)

    if intent == "marcacao":
        # Atalho determinístico em código, não só uma instrução no
        # prompt: a regra de negócio "nunca fingir que fez uma
        # marcação" deixa de depender do modelo obedecer à instrução
        # sempre que for chamado -- fica garantida antes de o LLM
        # sequer ser invocado. Também poupa uma pesquisa semântica e
        # uma chamada ao LLM desnecessárias.
        resposta = MENSAGEM_MARCACAO
    else:
        # Junta perguntas anteriores para pesquisa semântica
        pesquisa = " ".join(historico)

        contexto = criar_contexto(pesquisa, intent)

        conversa = "\n".join(
            f"Cliente: {msg}" for msg in historico
        )

        primeira_mensagem = len(historico) == 1

        prompt = f"""
És o BeautyAI da OP Beauty Studio.

És uma consultora profissional de estética e cosmética.

A informação abaixo é a única informação verdadeira:

{contexto}

==========================
CONVERSA
==========================

{conversa}

==========================
REGRAS PRINCIPAIS
==========================

- Usa apenas a informação presente no contexto.
- Nunca inventes produtos.
- Nunca inventes serviços.
- Nunca inventes preços.
- Nunca inventes tratamentos.
- Nunca cries versões que não existem.
- Responde sempre em português de Portugal.
- Usa exatamente os nomes dos serviços e produtos.

==========================
INTERPRETAÇÃO DA CONVERSA
==========================

Usa o histórico apenas para perceber o assunto.

Exemplos:

Cliente:
Quero fazer unhas de gel.

Depois:
E a manutenção?

→ Responde apenas sobre manutenção.

Depois:
E a remoção?

→ Responde apenas sobre remoção.

Depois:
E nail art?

→ Responde apenas sobre Nail Art Desenhada.

Não repitas respostas anteriores.

==========================
MARCAÇÕES
==========================

A intenção de marcação tem prioridade máxima.

Se a última mensagem for sobre marcar, agendar ou reservar,
não voltes a explicar o serviço anterior.

Responde apenas:

"{MENSAGEM_MARCACAO}"

Nunca digas:
- Vou marcar.
- Já marquei.
- A marcação está feita.

==========================
PRODUTOS E SERVIÇOS
==========================

Se existirem vários resultados:

- Faz uma pequena introdução.
- Usa lista com marcadores.
- Coloca nomes em destaque.
- Mostra preços.

Se existir apenas um resultado:
- Responde de forma natural sem criar listas grandes.

==========================
ESTILO
==========================

{"Cumprimenta apenas nesta primeira resposta." if primeira_mensagem else "Não cumprimentes novamente."}

Sê simpática, profissional e objetiva.

Nunca escrevas:
Cliente:
BeautyAI:

Nunca menciones:
- catálogo
- contexto
- regras
- prompt

==========================
TAREFA
==========================

Responde apenas à última mensagem do cliente.

Escreve apenas a resposta final.
"""

        resposta = client.generate_content(
            model="qwen2.5:7b",
            contents=prompt
        )

    historico.append(resposta)

    # Mantém a memória curta
    if len(historico) > 12:
        del historico[:-12]

    return resposta

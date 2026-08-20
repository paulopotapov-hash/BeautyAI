# BeautyAI

BeautyAI é um assistente virtual baseado em Inteligência Artificial desenvolvido para apoiar clínicas de estética e lojas de cosméticos no atendimento ao cliente.

O sistema utiliza um modelo de linguagem (LLM) executado localmente através do Ollama, combinado com Retrieval-Augmented Generation (RAG) e pesquisa semântica para responder apenas com informação existente no catálogo da empresa.

O principal objetivo é fornecer recomendações de produtos e serviços de forma contextual, evitando alucinações do modelo e mantendo as respostas consistentes com a informação disponível.

---

# Funcionalidades

- Assistente virtual especializado em cosmética e estética.
- Pesquisa semântica de produtos e serviços através de ChromaDB.
- Utilização de embeddings para encontrar informação relevante.
- Recomendações contextuais de produtos.
- Recomendações contextuais de serviços.
- Compreensão do histórico da conversa.
- Interpretador de intenções do utilizador.
- Execução totalmente local utilizando Ollama.

---

# Tecnologias utilizadas

- Python
- Ollama
- Qwen 2.5 7B
- ChromaDB
- Sentence Transformers
- JSON

---

# Arquitetura

```
Cliente
    │
    ▼
main.py
    │
    ▼
chatbot.py
    │
    ├────────► interpretador_acoes.py
    │
    ├────────► assistente.py
    │                │
    │                ▼
    │          Pesquisa Semântica
    │                │
    │                ▼
    │           ChromaDB
    │
    ▼
LLM (Qwen 2.5 via Ollama)
    │
    ▼
Resposta ao utilizador
```

---

# Estrutura do projeto

```
BeautyAI/

├── app/
│   └── client.py
│
├── services/
│   ├── assistente.py
│   ├── chatbot.py
│   ├── catalogo.py
│   ├── interpretador_acoes.py
│   └── servicos.py
│
├── data/
│   ├── catalogo_produtos.json
│   ├── catalogo_servicos.json
│   └── produtos.txt
│
├── tests/
│   ├── test_interpretador_acoes.py
│   ├── test_assistente.py
│   ├── test_catalogo.py
│   ├── test_servicos.py
│   └── test_chatbot.py
│
├── main.py
├── vetordb.py
├── pesquisa_semantica.py
├── requirements.txt
└── README.md
```

---

# Como funciona

1. O utilizador envia uma pergunta.

2. O histórico da conversa é utilizado para compreender o contexto da pergunta.

3. O interpretador de ações identifica a intenção do utilizador (produto, serviço, preço, marcação, etc.).

4. É efetuada uma pesquisa semântica na base vetorial para recuperar apenas a informação relevante.

5. Essa informação é utilizada para construir um prompt que é enviado ao modelo Qwen 2.5 executado localmente através do Ollama.

6. O modelo gera uma resposta baseada exclusivamente na informação recuperada, reduzindo o risco de inventar produtos, serviços ou preços.

**Nota sobre marcações:** quando a intenção detetada é "marcacao", o pedido nunca chega a ser enviado ao LLM — a resposta ("não posso marcar diretamente, contacte a OP Beauty Studio") é devolvida diretamente pelo código. Isto garante que a regra de negócio "nunca fingir que fez uma marcação" não depende de o modelo obedecer sempre a uma instrução no prompt; o prompt mantém a mesma instrução como camada extra de segurança, para o caso de o interpretador de intenções não apanhar uma formulação fora do habitual.

---

# Testes

```bash
pip install pytest
pytest -v
```

23 testes automatizados: classificação de intenção, construção de contexto (incluindo o encaminhamento por intenção vs. a heurística de palavras-chave original como reserva), delegação à pesquisa semântica, e o comportamento do chatbot — isolamento de histórico por sessão e o atalho de marcação. Correm sem rede nem base vetorial construída (a dependência pesada de `pesquisa_semantica.py` é substituída por um stub nos testes — ver `tests/conftest.py`).

---

# Instalação

Clonar o repositório:

```bash
git clone https://github.com/paulopotapov-hash/BeautyAI.git
cd BeautyAI
```

Criar um ambiente virtual:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Instalar dependências:

```bash
pip install -r requirements.txt
```

Criar a base vetorial:

```bash
python vetordb.py
```

Executar o projeto:

```bash
python main.py
```

---

# Objetivos do projeto

Este projeto foi desenvolvido com o objetivo de aprofundar conhecimentos em:

- Large Language Models (LLMs)
- Retrieval-Augmented Generation (RAG)
- Pesquisa Semântica
- Engenharia de Prompts
- Processamento de Linguagem Natural
- Desenvolvimento de Assistentes Inteligentes

---

# Trabalho futuro

As próximas evoluções previstas para o projeto incluem:

- Interface Web.
- Sistema de marcações.
- API REST.
- Memória persistente entre conversas.
- Integração com bases de dados reais.
- Suporte para múltiplas empresas.

---

# Nota sobre correções recentes

Durante uma revisão de código foram encontradas e corrigidas as seguintes questões:

- **Histórico de conversa partilhado globalmente** — antes desta correção, todos os clientes do processo partilhavam a mesma lista de histórico (um bug real que só ficaria visível ao adicionar uma interface multi-utilizador, exatamente um dos itens de "Trabalho futuro" acima). Agora o histórico é isolado por `session_id`, mantendo o comportamento anterior para quem usa `main.py` (CLI de utilizador único).
- **`app/config.py` removido** — exigia uma `GEMINI_API_KEY` nunca usada em lado nenhum do código; resíduo de uma versão anterior que usava a API do Gemini, antes de o projeto passar a usar exclusivamente Ollama local.
- **Pasta `chroma_db/` removida do repositório** — estava committada mas o código real liga sempre a uma pasta `vectordb/` (corretamente ignorada pelo Git); `chroma_db/` nunca foi lida nem escrita por nada.
- **`interpretador_acoes.py` estava escrito mas nunca era chamado** — o README já descrevia isto como parte do fluxo, mas o código não correspondia. Agora está realmente ligado ao `chatbot.py`.

---

# Autor

Paulo Potapov

Projeto desenvolvido para aprendizagem, investigação e portefólio na área de Inteligência Artificial.

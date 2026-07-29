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
│   ├── client.py
│   └── config.py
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
├── chroma_db/
│
├── tests/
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

# Autor

Paulo Potapov

Projeto desenvolvido para aprendizagem, investigação e portefólio na área de Inteligência Artificial.

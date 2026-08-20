import json
import chromadb
from sentence_transformers import SentenceTransformer

modelo = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(path="vectordb")


def carregar_json(caminho):
    with open(caminho, "r", encoding="utf-8") as f:
        return json.load(f)


def criar_base():

    try:
        client.delete_collection("beautyai")
    except Exception:
        pass

    collection = client.get_or_create_collection("beautyai")

    produtos = carregar_json("data/catalogo_produtos.json")

    for i, p in enumerate(produtos):

        texto = f"""
Produto: {p['nome']}
Marca: {p['marca']}
Categoria: {p['categoria']}
Tipo de pele: {p['tipo_pele']}
Descrição: {p['descricao']}
Preço: {p['preco']} €
"""

        embedding = modelo.encode(texto).tolist()

        collection.add(
            ids=[f"produto_{i}"],
            documents=[texto],
            embeddings=[embedding],
            metadatas=[{
                "tipo": "produto",
                "nome": p["nome"],
                "marca": p["marca"],
                "categoria": p["categoria"],
                "tipo_pele": p["tipo_pele"],
                "descricao": p["descricao"],
                "preco": str(p["preco"])
            }]
        )

    servicos = carregar_json("data/catalogo_servicos.json")

    for i, s in enumerate(servicos):

        texto = f"""
Serviço: {s['nome']}
Categoria: {s['categoria']}
Descrição: {s['descricao']}
Preço: {s['preco']} €
"""

        embedding = modelo.encode(texto).tolist()

        collection.add(
            ids=[f"servico_{i}"],
            documents=[texto],
            embeddings=[embedding],
            metadatas=[{
                "tipo": "servico",
                "nome": s["nome"],
                "categoria": s["categoria"],
                "descricao": s["descricao"],
                "preco": str(s["preco"])
            }]
        )

    print("\n✅ Base vetorial criada!")
    print(f"📦 Produtos: {len(produtos)}")
    print(f"📦 Serviços: {len(servicos)}")
    print(f"📦 Total: {len(produtos)+len(servicos)} documentos")


if __name__ == "__main__":
    criar_base()
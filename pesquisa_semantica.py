import chromadb
from sentence_transformers import SentenceTransformer

# Modelo de embeddings
modelo = SentenceTransformer("all-MiniLM-L6-v2")

# Liga à base vetorial
client = chromadb.PersistentClient(path="vectordb")

collection = client.get_collection("beautyai")


def pesquisar(texto, tipo, limite=8):

    embedding = modelo.encode(texto).tolist()

    resultados = collection.query(
        query_embeddings=[embedding],
        n_results=limite,
        where={"tipo": tipo}
    )

    return resultados["metadatas"][0]
import json

with open("data/catalogo_produtos.json", "r", encoding="utf-8") as f:
    produtos = json.load(f)

print("Produtos carregados:", len(produtos))

for produto in produtos[:3]:
    print(produto["nome"])
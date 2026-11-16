# banco_dados.py
import json
import os
from models import Produto

PASTA_DADOS = "dados"
ARQUIVO_PRODUTOS = os.path.join(PASTA_DADOS, "produtos.json")
ARQUIVO_VENDAS = os.path.join(PASTA_DADOS, "vendas.json")


def inicializar_banco():
    if not os.path.exists(PASTA_DADOS):
        os.makedirs(PASTA_DADOS)

    if not os.path.exists(ARQUIVO_PRODUTOS):
        produtos_iniciais = [
            Produto(1, "Café Expresso", "Bebidas Quentes", 5.00, 30).to_dict(),
            Produto(2, "Cappuccino Italiano", "Bebidas Quentes", 9.50, 20).to_dict(),
            Produto(3, "Iced Latte", "Bebidas Geladas", 11.00, 15).to_dict(),
            Produto(4, "Pão de Queijo", "Salgados", 4.50, 40).to_dict(),
            Produto(5, "Croissant de Chocolate", "Doces", 8.50, 12).to_dict(),
            Produto(6, "Fatia de Bolo Red Velvet", "Doces", 12.00, 10).to_dict(),
        ]
        salvar_produtos_dict(produtos_iniciais)

    if not os.path.exists(ARQUIVO_VENDAS):
        with open(ARQUIVO_VENDAS, "w", encoding="utf-8") as f:
            json.dump([], f, indent=4, ensure_ascii=False)


def carregar_produtos():
    inicializar_banco()
    with open(ARQUIVO_PRODUTOS, "r", encoding="utf-8") as f:
        dados = json.load(f)
    return [
        Produto(p["id"], p["nome"], p["categoria"], p["preco"], p["estoque"])
        for p in dados
    ]


def salvar_produtos(lista_objetos_produto):
    dados = [p.to_dict() for p in lista_objetos_produto]
    salvar_produtos_dict(dados)


def salvar_produtos_dict(lista_dicts):
    with open(ARQUIVO_PRODUTOS, "w", encoding="utf-8") as f:
        json.dump(lista_dicts, f, indent=4, ensure_ascii=False)


def registrar_venda(pedido):
    inicializar_banco()
    vendas = carregar_vendas()
    vendas.append(pedido.to_dict())
    with open(ARQUIVO_VENDAS, "w", encoding="utf-8") as f:
        json.dump(vendas, f, indent=4, ensure_ascii=False)


def carregar_vendas():
    inicializar_banco()
    with open(ARQUIVO_VENDAS, "r", encoding="utf-8") as f:
        return json.load(f)

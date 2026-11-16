# models.py
from datetime import datetime


class Produto:

    def __init__(self, id_prod, nome, categoria, preco, estoque):
        self.id = id_prod
        self.nome = nome
        self.categoria = categoria
        self.preco = float(preco)
        self.estoque = int(estoque)

    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "categoria": self.categoria,
            "preco": self.preco,
            "estoque": self.estoque,
        }


class Pedido:

    def __init__(self, id_pedido, cliente):
        self.id = id_pedido
        self.cliente = cliente
        self.data = datetime.now().strftime("%d/%m/%Y %H:%M")
        self.itens = []
        self.total = 0.0

    def adicionar_item(self, produto, quantidade):
        subtotal = produto.preco * quantidade
        self.itens.append({
            "id_produto": produto.id,
            "nome": produto.nome,
            "quantidade": quantidade,
            "preco_unitario": produto.preco,
            "subtotal": subtotal,
        })
        self.total += subtotal

    def to_dict(self):
        return {
            "id": self.id,
            "cliente": self.cliente,
            "data": self.data,
            "itens": self.itens,
            "total": self.total,
        }

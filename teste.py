import unittest
from models import Pedido, Produto


class TestCafeteria(unittest.TestCase):

    def test_criacao_produto(self):
        p = Produto(1, "Expresso", "Bebidas", 5.0, 10)
        self.assertEqual(p.nome, "Expresso")
        self.assertEqual(p.preco, 5.0)
        self.assertEqual(p.estoque, 10)

    def test_calculo_pedido(self):
        p1 = Produto(1, "Expresso", "Bebidas", 5.0, 10)
        p2 = Produto(2, "Bolo", "Doces", 8.0, 5)

        pedido = Pedido(1, "Maria")
        pedido.adicionar_item(p1, 2)  # 10.0
        pedido.adicionar_item(p2, 1)  # 8.0

        self.assertEqual(pedido.total, 18.0)
        self.assertEqual(len(pedido.itens), 2)


if __name__ == "__main__":
    unittest.main()

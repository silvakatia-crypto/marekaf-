from banco_dados import (
    carregar_produtos,
    carregar_vendas,
    registrar_venda,
    salvar_produtos,
)
from models import Pedido, Produto
from relatorios import gerar_relatorio_financeiro, verificar_estoque_baixo


def mostrar_cardapio(produtos):
    print("\n" + "=" * 65)
    print(f"{'ID':<4} {'Produto':<25} {'Categoria':<16} {'Preço':<10} {'Estoque'}")
    print("-" * 65)
    for p in produtos:
        print(
            f"{p.id:<4} {p.nome:<25} {p.categoria:<16}"
            f" R$ {p.preco:<7.2f} {p.estoque} un."
        )
    print("=" * 65)


def fluxo_novo_pedido():
    produtos = carregar_produtos()
    mostrar_cardapio(produtos)

    cliente = input("\nNome do cliente: ").strip() or "Cliente Balcão"
    vendas = carregar_vendas()
    novo_id = len(vendas) + 1
    pedido = Pedido(novo_id, cliente)

    while True:
        try:
            id_escolhido = int(
                input("\nID do produto para adicionar (0 para finalizar): ")
            )
            if id_escolhido == 0:
                break

            produto = next(
                (p for p in produtos if p.id == id_escolhido), None
            )
            if not produto:
                print("ID inválido!")
                continue

            qtd = int(input(f"Quantidade de '{produto.nome}': "))
            if qtd <= 0:
                print("Quantidade deve ser maior que zero.")
                continue

            if qtd > produto.estoque:
                print(
                    f"Estoque insuficiente! Disponível: {produto.estoque} un."
                )
                continue

            produto.estoque -= qtd
            pedido.adicionar_item(produto, qtd)
            print(f"-> {qtd}x {produto.nome} adicionado ao pedido.")

        except ValueError:
            print("Digite apenas números válidos.")

    if not pedido.itens:
        print("\nPedido cancelado (nenhum item adicionado).")
        return

    salvar_produtos(produtos)
    registrar_venda(pedido)

    print("\n" + "*" * 40)
    print(f"RECIBO #{pedido.id} - Cliente: {pedido.cliente}")
    print(f"Data: {pedido.data}")
    print("-" * 40)
    for item in pedido.itens:
        print(
            f"{item['quantidade']}x {item['nome']:<22}"
            f" R$ {item['subtotal']:.2f}"
        )
    print("-" * 40)
    print(f"TOTAL PAGO: R$ {pedido.total:.2f}")
    print("*" * 40)


def menu_gerente():
    while True:
        print("\n--- ÁREA DO GERENTE ---")
        print("1. Cadastrar Novo Produto")
        print("2. Repor Estoque")
        print("3. Relatório Financeiro")
        print("4. Verificar Estoque Baixo")
        print("0. Voltar ao Menu Principal")

        op = input("Escolha: ")
        produtos = carregar_produtos()

        if op == "1":
            nome = input("Nome do produto: ")
            categoria = input("Categoria (ex: Bebidas, Doces, Salgados): ")
            try:
                preco = float(input("Preço (ex: 7.50): ").replace(",", "."))
                estoque = int(input("Quantidade inicial em estoque: "))
                novo_id = max((p.id for p in produtos), default=0) + 1
                produtos.append(
                    Produto(novo_id, nome, categoria, preco, estoque)
                )
                salvar_produtos(produtos)
                print(f"Produto '{nome}' cadastrado com sucesso!")
            except ValueError:
                print("Erro: Preço ou estoque inválidos.")

        elif op == "2":
            mostrar_cardapio(produtos)
            try:
                id_prod = int(input("ID do produto para repor: "))
                produto = next((p for p in produtos if p.id == id_prod), None)
                if produto:
                    qtd = int(input("Quantidade a adicionar: "))
                    if qtd > 0:
                        produto.estoque += qtd
                        salvar_produtos(produtos)
                        print(f"Novo estoque de {produto.nome}: {produto.estoque} un.")
                else:
                    print("Produto não encontrado.")
            except ValueError:
                print("Digite um número válido.")

        elif op == "3":
            gerar_relatorio_financeiro()

        elif op == "4":
            verificar_estoque_baixo()

        elif op == "0":
            break
        else:
            print("Opção inválida.")


def main():
    while True:
        print("\n========================================")
        print("      CAFETERIA MAREKAFÉ - SISTEMA        ")
        print("========================================")
        print("1. Ver Cardápio")
        print("2. Registrar Novo Pedido")
        print("3. Área do Gerente (Estoque / Relatórios)")
        print("0. Sair")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            mostrar_cardapio(carregar_produtos())
        elif opcao == "2":
            fluxo_novo_pedido()
        elif opcao == "3":
            menu_gerente()
        elif opcao == "0":
            print("Sistema finalizado!")
            break
        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    main()

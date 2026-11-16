from banco_dados import carregar_produtos, carregar_vendas


def gerar_relatorio_financeiro():
    vendas = carregar_vendas()
    print("\n" + "=" * 45)
    print("         RELATÓRIO FINANCEIRO")
    print("=" * 45)

    if not vendas:
        print("Nenhuma venda registrada até o momento.")
        return

    faturamento_total = sum(v["total"] for v in vendas)
    total_pedidos = len(vendas)
    ticket_medio = faturamento_total / total_pedidos

    # Contagem de itens vendidos
    contagem_produtos = {}
    for venda in vendas:
        for item in venda["itens"]:
            nome = item["nome"]
            contagem_produtos[nome] = (
                contagem_produtos.get(nome, 0) + item["quantidade"]
            )

    mais_vendido = max(contagem_produtos, key=contagem_produtos.get)

    print(f"Total de Pedidos:      {total_pedidos}")
    print(f"Faturamento Bruto:     R$ {faturamento_total:.2f}")
    print(f"Ticket Médio:          R$ {ticket_medio:.2f}")
    print(
        f"Produto Mais Vendido:  {mais_vendido}"
        f" ({contagem_produtos[mais_vendido]} un.)"
    )
    print("=" * 45)


def verificar_estoque_baixo(limite=5):
    produtos = carregar_produtos()
    criticos = [p for p in produtos if p.estoque <= limite]

    print("\n--- ALERTA DE ESTOQUE BAIXO ---")
    if not criticos:
        print("Todos os produtos estão com estoque normal.")
    else:
        for p in criticos:
            print(f"[ATENÇÃO] {p.nome} - Restam apenas {p.estoque} unidades!")


produtos = [
    {"nome": "Brigadeiro", "preco": 3.00, "estoque": 20},
    {"nome": "Brownie", "preco": 10.00, "estoque": 10},
    {"nome": "Copo da Felicidade", "preco": 12.00, "estoque": 8},
    {"nome": "Baby Vulcao", "preco": 15.00, "estoque": 5}
]


def carregar_estoque():
    try:
        with open("estoque.txt", "r", encoding="utf-8") as arquivo:
            for produto in produtos:
                produto["estoque"] = int(arquivo.readline())

    except FileNotFoundError:
        salvar_estoque()


def salvar_estoque():
    with open("estoque.txt", "w", encoding="utf-8") as arquivo:
        for produto in produtos:
            arquivo.write(str(produto["estoque"]) + "\n")


def mostrar_cardapio():
    print("\n===== CARDAPIO MANUPE =====")

    for produto in produtos:
        print(
            produto["nome"],
            "- R$",
            produto["preco"],
            "- Estoque:",
            produto["estoque"]
        )


def vender():
    mostrar_cardapio()

    nome = input("\nQual doce deseja comprar? ").lower()

    for produto in produtos:
        if produto["nome"].lower() == nome:
            quantidade = int(input("Quantidade: "))

            if quantidade > 0 and quantidade <= produto["estoque"]:
                total = produto["preco"] * quantidade
                produto["estoque"] -= quantidade

                salvar_estoque()

                print("Total da venda: R$", total)

                with open("vendas.txt", "a", encoding="utf-8") as arquivo:
                    arquivo.write(
                        produto["nome"] + " - " +
                        str(quantidade) + " unidade(s) - R$ " +
                        str(total) + "\n"
                    )

                print("Venda realizada!")

            else:
                print("Quantidade invalida ou estoque insuficiente!")

            return

    print("Produto nao encontrado!")


def relatorio_vendas():
    print("\n===== RELATORIO DE VENDAS =====")

    try:
        with open("vendas.txt", "r", encoding="utf-8") as arquivo:
            print(arquivo.read())

    except FileNotFoundError:
        print("Nenhuma venda realizada ainda.")


carregar_estoque()

while True:
    print("\n===== MANUPE =====")
    print("1 - Mostrar cardapio")
    print("2 - Realizar venda")
    print("3 - Relatorio de vendas")
    print("0 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        mostrar_cardapio()

    elif opcao == "2":
        vender()

    elif opcao == "3":
        relatorio_vendas()

    elif opcao == "0":
        print("Encerrando o ManuPe!")
        break

    else:
        print("Opcao invalida!")

import json

def carregar_gastos():
    try:
        with open("gastos.json", "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []

gastos = carregar_gastos()

def salvar_gastos():
    with open("gastos.json", "w", encoding="utf-8") as arquivo:
        json.dump(gastos, arquivo, indent=4, ensure_ascii=False)

def adicionar_gasto():
    nome = input("Nome do gasto (ex: Mercado, uber):")

    while True:
        try:
            valor = float(input("Valor do gasto: R$ ").replace(",", "."))
            break
        except ValueError:
            print("Valor inválido! Digite apenas números (ex: 25.50 ou 25,50).\n")

    item = {"nome": nome, "valor": valor}
    gastos.append(item)
    salvar_gastos()
    print("Gasto adicionado com sucesso!\n")

def mostrar_resumo():
    print("\n--- RESUMO DOS GASTOS ---")
    total = 0
    for item in gastos:
        print(f"- {item['nome']}: R$ {item['valor']:.2f}")
        total = total + item["valor"]
    print(f"total geral: R$ {total:.2f}\n")

def mostrar_maior_gasto():
        if len(gastos) == 0:
            print("nNhenhum gasto cadastrado ainda.\n")
            return

        maior = gastos[0]
        for item in gastos:
            if item["valor"] > maior["valor"]:
                maior = item

        print(f"\nMaior gasto: {maior['nome']} - R$ {maior['valor']:.2f}\n")
while True:
    print("1 - adiconar gasto")
    print("2 - ver resumo")
    print("3 - sair")
    print("4 - ver maior gasto")
    opcao = input("Escolha uma opção:")

    if opcao == "1":
        adicionar_gasto()
    elif opcao == "2":
        mostrar_resumo()
    elif opcao == "4":
        mostrar_maior_gasto()
    elif opcao == "3":
        print("Encerrando o sistema...")
        break
    else:
        print("opção inválida! tente novamente.\n")
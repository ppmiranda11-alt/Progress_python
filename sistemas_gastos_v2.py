extrato = []
continuar = "s"

while continuar == "s":
    item = input("nome do gasto: ")
    categoria = input("categoria (comida, estudo, lazer): ")
    valor = float(input("valor: R$ "))

    registro = {
        "item": item,
        "categoria": categoria,
        "valor": valor
    }
    extrato.append(registro)
    continuar = input("Quer adicionar outro gasto? (s/n): ").lower()
print("\n=== Extrato Detalhado ===")
total = 0
for gasto in extrato:
    print(f"- {gasto['item']} ({gasto['categoria']}): R$ {gasto['valor']:.2f}")
    total = total + gasto['valor']
print(f"\ntotal geral: R$ {total:.2f}")


    
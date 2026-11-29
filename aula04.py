gastos =[]

for i in range(1, 4):
    valor = float(input(f"Digite o gasto {i}: R$ "))
    gastos.append(valor)

print(f"lista completa: {gastos}")
print(f"maior gasto: R$ {max(gastos):.2f}")
print(f"total gasto: R$ {sum(gastos):.2f}")
print(f"quantidade de itens: {len(gastos)}")

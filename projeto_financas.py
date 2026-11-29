limite = float(input("qual seu limite de gastos no mes? R$"))
gastos = []
valor = -1
while valor != 0:
    valor = float(input("digite o gasto (ou 0 para sair): R$ "))
    if valor > 0:
        gastos.append(valor)
total = sum(gastos)
print(f"quantidade de gastos: {len(gastos)}")
print(f"maior gasto: R$ {max(gastos):.2f}")
print(f"total gasto: R$ {total:.2f}")

if total <= limite:
    print(f"dentro do orcamento! sobrou R$ {limite - total:.2f}")
else:
    print(f"estourou o limite! passou R$ {total - limite:.2f}")
 

total_gasto = 0
valor = -1

while valor != 0:
    valor = float(input("Digite o valor do gasto ( ou 0 para encerrar): R$"))
    total_gasto = total_gasto + valor
print(f"total gasto hoje: R$ {total_gasto:.2f}")

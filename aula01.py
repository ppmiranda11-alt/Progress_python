nome = input("Digite seu nome:" )
meta = float(input("Quanto você quer juntar nas férias? R$"))
meses = int(input("Em quantos meses pretende juntar?"))
por_mes = meta / meses 
print(f"foco total, {nome}! Você precisa guardar R$ {por_mes:.2f} por mês.")
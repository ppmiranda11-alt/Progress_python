meta = float(input("Qual é a sua meta de economia no mês? R$"))
guardado = float(input("Quanto voce conseguiu guardar este mês? R$"))
if guardado >= meta:
    print("Parabens! Voçe bateu sua meta financeira do mês")
elif guardado >= meta /2:
    print("Bom progresso! voçe já passou da metade da sua meta")
else:
    print("Foco total! Ainda falta bastante, segure os gastos.")
    
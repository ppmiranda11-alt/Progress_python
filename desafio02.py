valor = float(input("Valor do produto: R$"))
forma = int(input("Digite 1 para pix (10% de desconto) ou 2 para cartão:"))
if forma == 1:
    total = valor * 0.90
    print(f"No pix fica R$ {total:.2f}")
else:
 print(f"No cartao fica R$ {valor:.2f}")

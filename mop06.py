def aplicar_desconto(preco, porcentagem):
    desconto = preco * (porcentagem / 100)
    valor_final = preco - desconto
    return valor_final
notebook = aplicar_desconto(3000, 10)
curso = aplicar_desconto(200, 25)
print(f"notebook com 10% off: R$ {notebook:.2f}")
print(f"curso com 25% off: R$ {curso:.2f}")

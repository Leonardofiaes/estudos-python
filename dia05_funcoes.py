def calcular_comissao(valor_venda, percentual):
    return valor_venda * (percentual/100)
print(calcular_comissao(2000, 5))

def aplicar_desconto(compra):
    if compra <= 100:
        return compra
    elif compra <= 500:
        return compra * 0.95
    else:
        return compra * 0.90

print(aplicar_desconto(80))    # 80
print(aplicar_desconto(300))   # 285.0
print(aplicar_desconto(600))   # 540.0
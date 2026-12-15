vendas = [100, 200, 300]
vendas.append(400)
vendas.append(250)
print(f"Foram feitas {len(vendas)} vendas, o total é {sum(vendas)} e o ticket médio é {sum(vendas) / len(vendas)}")

produto = {
    "nome": "Camiseta",
    "preco": 79.90,
    "estoque": 20
}

qtd_vendas = int(input("Digite quantas vendas foram feitas: "))
print(f"foram feitas {qtd_vendas} vendas")
produto["estoque"] -= qtd_vendas
print(f"Nome do item é: {produto['nome']}, seu preço é: R$ {produto['preco']} e existem {produto['estoque']} no estoque atualmente")
nome = "  leonardo fiaes  "
#print(f"Cliente: {nome.strip().title()}")

produto = "CAMISETA-PRETA"
#print(f"Produto: {produto.replace('-', ' ').title()}")

def formatar_recibo(cliente, produto, valor):
    # limpa cliente e produto, formata o valor, devolve a frase
    return f"Cliente: {cliente.strip().title()}, Produto: {produto.replace('-', ' ').title()}, Valor: R$ {valor:.2f}"

print(formatar_recibo("  leonardo fiaes  ", "CAMISETA-PRETA", 79.9))
vendas = [100, 200, 300]
total = 0

for venda in vendas:
    total += venda

print(f"O total é {total}")

meta = 10000
vendido = 8500
vendas_faltando = 0

while vendido < meta:
    vendido += 500
    vendas_faltando += 1

print(f"{vendas_faltando} Vendas totais")
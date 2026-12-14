compra = float(input("Digite o valor da compra: "))

if compra <= 100:
    print("sem desconto")
    print (f"O valor final é:  {compra}")

elif compra <= 500:
    print("5% de desconto")
    print (f"O valor final é:  {compra - (compra * 0.05)}")
else:
    print("10% de desconto")
    print (f"O valor final é:  {compra - (compra * 0.1)}")
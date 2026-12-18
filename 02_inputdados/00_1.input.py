nome = input("Digite um nome: ")

valor = float(input("Digite um valor: "))
quantidade = int(input("Digite uma quantidade:"))

total = valor * quantidade
print(f"Valor digitado: R$ {valor:.2f}".replace(".",","))
print(f"Quantidade: {quantidade}")
print(f"Saldo total: {total}".replace(".",","))
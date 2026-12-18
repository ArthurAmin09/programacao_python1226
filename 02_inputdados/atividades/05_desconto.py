produto = input("Produto: ")
preco = float(input("Preço unitário: ").replace(",","."))
quantidade = int(input("Quantidade: "))
taxa = float(input("Percentual de desconto: "))
linha = "=" * 40

subtotal = preco * quantidade
desconto = subtotal * taxa / 100
total = subtotal - desconto

print(linha)
print("RESUMO DA VENDA")
print(linha)

print(f"Produto: {produto}")
print(f"Preço unitário: R$ {preco:.2f}")
print(f"Quantidade: {quantidade}")
print(f"Subtotal: R$ {subtotal:.2f}")
print(f"Desconto: R$ {taxa:2f}")
print(f"Valor com desconto: R$ {desconto:.2f}")
print(f"Total a pagar: R$ {total:.2f}")

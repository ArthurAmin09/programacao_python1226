cliente = input("Cliente: ")
produto = input("Produto: ")
preco = float(input("Preço unitário: "))
quantidade = int(input("Quantidade:"))
servico = float(input("Valor do serviço: "))
taxa = float(input("Desconto (%): "))
parcelas = int(input("Quantidade de parcelas (mínimo 1): "))
linha = "=" * 40

total_produtos = preco * quantidade
subtotal = total_produtos + servico
desconto = subtotal * taxa / 100
total = subtotal - desconto
valor_parcela = total / parcelas

print(linha)

print(f"\n{linha}\nORÇAMENTO COMERCIAL\n{linha}")

print(f"Cliente: {cliente}")
print(f"Produto: {produto}")
print(f"Quantidade: {quantidade}")
print(f"Total dos produtos: R$ {total_produtos:.2f}")
print(f"Serviço: R$ {servico:.2f}")
print(f"Subtotal: R$ {subtotal:.2f}")
print(f"Desconto: R$ {desconto:.2f}")
print(f"Total: R$ {total:.2f}")
print(f"Pagamento: R$ {parcelas}x de R$ {valor_parcela:.2f}")
print(linha)
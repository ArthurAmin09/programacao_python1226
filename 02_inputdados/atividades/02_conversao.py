produto = input("Produto:".strip())
quantidade = int(input("Quantidade:"))
preco = float(input("Preço:").replace(",","."))
linha = "=" * 40

print(linha)
print("CADASTRO DE PRODUTO")
print(linha)

print(f"Produto: {produto}")
print(f"Quantidade: {quantidade}")
print(f"Preço: R$ {preco:.2f}")

print("\nTIPOS DE DADOS")
print(type(produto))
print(type(quantidade))
print(type(preco))
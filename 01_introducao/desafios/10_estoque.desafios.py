codigo = 101
produto = "Notebook"
categoria = "Informática"
linha = "=" * 40
compra = 1800.00
venda = 2500.00
quantidade = 4
custo_total = compra * quantidade
receita_potencial = venda * quantidade
lucro = receita_potencial - custo_total


print(linha)
print(f"Arthur informártica  - CONTROLE DE ESTOQUE")
print(linha)

print(f"Código: {codigo}")
print(f"Produto: {produto}")
print(f"Categoria: {categoria}")
print(f"Quantidade: {quantidade}")
print(f"Preço de compra: R$ {compra:.2f}")
print(f"Preço de venda: R$ {venda:.2f}")
print(linha)

print(f"Custo Total: R$ {custo_total:.2f}")
print(f"Receita potencial: R$ {receita_potencial:.2f}")
print(f"Lucro bruto potencial: R$ {lucro}")
print(linha)

largura = 10
comprimento = 25
preco_m2 = 180.00
area = largura * comprimento
total = area * preco_m2

print(f"ORÇAMENTO DO TERRENO")
print(f"Largura: {largura} m")
print(f"Comprimento: {comprimento} m")
print(f"Área: {area:.2f} m²")
print(f"Preço por m²: R$ {preco_m2:.2f}")
print(f"Valor Total: {total:.2f}")
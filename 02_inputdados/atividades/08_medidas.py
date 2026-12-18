largura = float(input("Largura em metros: "))
comprimento = float(input("Comprimento em metros: "))
preco_m2 = float(input("Preço por metro quadrado: "))
linha = "=" * 40

area = largura * comprimento
perimetro = 2 * (largura + comprimento)
valor_total = area * preco_m2

print(linha)
print("AVALIAÇÃO DE TERRENO")
print(linha)

print(f"Largura: {largura:.2f}")
print(f"Comprimento: {comprimento:.2f}")
print(f"Perímetro: {perimetro:.2f}")

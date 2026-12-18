nome = input("Nome do aluno: ")
linha = "=" * 40

n1 = float(input("Primeira nota:"))
n2 = float(input("Segunda nota:"))
n3 = float(input("Terceira nota:"))


media = (n1 + n2 + n3) / 3

print(linha)
print(f"BOLTIM ESCOLAR")
print(linha)

print(f"Aluno: {nome}")
print(f"Nota 1: {n1:.2f}")
print(f"Nota 2: {n2:.2f}")
print(f"Nota 3: {n3:.2f}")
print(f"Média: {media:.2f}")

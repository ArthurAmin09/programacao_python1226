funcionario = input("Funcionário: ")
salario_base = float(input("Salário-base: "))
taxa_gratificacao = float(input("Gratificação (%): "))
taxa_desconto = float(input("Desconto sobre o salário-base (%): "))
linha = "=" * 40

gratificacao = salario_base * taxa_gratificacao / 100
desconto = salario_base * taxa_desconto / 100
salario_final = salario_base + gratificacao - desconto

print(linha)
print("FOLHA DE PAGAMENTO SIMPLIFICADA")
print(linha)

print(f"Funcionários: {funcionario}")
print(f"Salário base: R$ {salario_base:.2f}")
print(f"Gratificação: R$ {gratificacao:.2f}")
print(f"Desconto: R$ {desconto:.2f}")
print(f"Salário Final: R$ {salario_final:.2f}")
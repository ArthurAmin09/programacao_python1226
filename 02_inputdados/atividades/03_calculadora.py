n1 = int(input("Primeiro número inteiro:"))
n2 = int(input("Segundo número inteiro diferente de zero:"))
linha = "=" * 40

soma = n1 + n2
subtracao = n1 - n2
multiplicacao = n1 * n2
divisao = n1 / n2
quociente = n1 // n2
resto = n1 % n2
potencia = n1 ** n2

print(linha)
print("CALCULADORA ARITMÉTICA")
print(linha)

print(f"Soma: {soma}")
print(f"Subtração: {subtracao}")
print(f"Multiplicação: {multiplicacao}")
print(f"Divisão: {divisao:.2f}")
print(f"Divisão pelo piso: {quociente}")
print(f"Resto: {resto}")
print(f"Potência: {potencia}")

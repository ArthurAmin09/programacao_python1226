titular = "Arthur Amin"
saldo_incial = 20000.000
deposito = 500.00
saque = 200.00
saldo_final = (saldo_incial + deposito) - saque
linha = "=" * 40

print(linha)
print(f"EXTRATO FINANCEIRO")
print(linha)
print(f"Titular: {titular}")
print(f"Saldo inicial: R$ {saldo_incial:.2f}")
print(f"Depósito: R$ {deposito:.2f}")
print(f"Saque: R$ {saque:.2f}")
print(f"Saldo Final: R$ {saldo_final:.2f}")
print(linha)

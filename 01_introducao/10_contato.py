# Configurações do sistema
TITULO = "GERENCIAMENTO DE CONTATOS"
linha = "=" * 40

# Dados do contato 
codigo = 1
nome = "Arthur Amin"
telefone = "(85) 99999-9999"
email = "arthur.amin09@gmail.com"
cidade = "Caucaia"
categoria = "Cliente"
ativo = True

# Apresentação do cabeçalho
cabecalho = f"{linha}\n{TITULO}\n{linha}"

print(cabecalho)

# Apresentação dos dados
print(f"Código: {codigo}")
print(f"Nome: {nome}")
print(f"Telefone: {telefone}")
print(f"Email: {email}")
print(f"Cidade: {cidade}")
print(f"Categoria: {categoria}")
print(f"Ativo: {ativo}")

print(linha)
import re

# Entrada do usuário
entrada = input("Digite um Email: ")

# Compilação do padrão regex
padrao = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")

# Verificação do e-mail
if re.fullmatch(padrao, entrada):
    print("Email Válido!")
else:
    print("Email Inválido!")









from datetime import date
date.today().year
ano_atual = date.today().year
ano_nascimento = int(input('Digite o ano em que você nasceu: '))
idade = ano_atual - ano_nascimento
print(f'Você tem {idade} anos')
# Exercício 041 - Classificando Atletas
# A Confederação Nacional de Natação precisa de um programa que leia o ano de nascimento de um atleta e mostre sua categoria, de acordo com a idade:
# - Até 9 anos: MIRIM
# - Até 14 anos: INFANTIL
# - Até 19 anos: JÚNIOR
# - Até 25 anos: SÊNIOR
# - Acima de 25 anos: MASTER

from datetime import date
ano_atual = date.today().year
ano_nasc = int(input('Em que ano você nasceu?\n'))
idade = ano_atual - ano_nasc

if idade <= 9:
	print(f'Você tem {idade} anos e faz parte da categoria MIRIM de Natação.')
elif idade > 9 and idade <=14:
	print(f'Você tem {idade} anos e faz parte da categoria INFANTIL de Natação.')
elif idade > 14 and idade <= 19:
	print(f'Você tem {idade} anos e faz parte da categoria JÚNIOR de Natação.')
elif idade > 19 and idade <= 25:
	print(f'Você tem {idade} anos e faz parte da categoria SÊNIOR de Natação.')
elif idade > 25:
	print(f'Você tem {idade} anos e faz parte da categoria MASTER de Natação.')

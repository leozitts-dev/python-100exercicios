# Exercício 054 - Grupo da Maioridade
# Crie um programa que leia o ano de nascimento de sete pessoas. No final, mostre quantas pessoas já atingiram a maioridade e quantas ainda não.

from datetime import date

maior = 0
menor = 0
atual = date.today().year

for i in range(1,8):
	nasc = int(input(f'{i}ª Data de nascimento: '))
	idade = atual - nasc
	if idade >= 18:
		maior = maior + 1
	else:
		menor = menor + 1

print(f'\n{maior} pessoas já atingiram a maioridade e {menor} pessoas ainda são menores de idade.')

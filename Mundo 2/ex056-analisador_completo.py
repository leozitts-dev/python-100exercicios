# Exercício 056 - Analisador completo
# Desenvolva um programa que leia o nome, idade e sexo de 4 pessoas. No final do programa, mostre: a média de idade do grupo, qual é o nome do homem mais velho e quantas mulheres têm menos de 20 anos.

maior_idade = 0
velho = ''
menos20 = 0
soma_idades = 0

for i in range(1,5):
	print('-' * 15)
	print(f'{i}ª PESSOA:')
	print('-' * 15)
	nome = str(input('Nome: ')).strip()
	while True:
		try:
			idade = int(input('Idade: '))
			if 0 <= idade <= 120:
				break
			else:
				print('Idade inválida! Digite entre 0 e 120.')
		except ValueError:
			print('Idade inválida! Digite apenas números.')
	soma_idades = soma_idades + idade
	sexo = str(input('Sexo [M/F]:')).strip().upper()
	while sexo != 'M' and sexo != 'F':
		sexo = str(input('Opção de Sexo inválida! Tente novamente.\nDigite o Sexo correspondente [M/F]: : ')).strip().upper()
	if sexo == 'M' and idade > maior_idade:
		maior_idade = idade
		velho = nome
	if sexo == 'F' and idade < 20:
		menos20 = menos20 + 1
		
media = soma_idades / 4

print('-' * 40)
print(f'A média de idade do grupo é de {media:.0f} anos.')
if velho:
	print(f'O Homem mais velho tem {maior_idade} anos e se chama {velho}.')
else:
	print('Não há homens no grupo.')
if menos20 != 0:
	print(f'{menos20} Mulher(es) tem menos de 20 anos.')
else:
	print('Não há mulheres com menos de 20 anos no grupo.')

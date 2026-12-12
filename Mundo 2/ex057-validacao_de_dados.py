# Exercício 057 - Validação de Dados
# Faça um programa que leia o sexo de uma pessoa, mas só aceite os valores 'M' ou 'F'. Caso esteja errado, peça a digitação novamente até ter um valor correto.

sexo = str(input('Informe seu sexo [M/F]: ')).strip().upper()

while sexo != 'M' and sexo != 'F':
	sexo = str(input('Opção inválida! Informe seu sexo [M/F]: ')).strip().upper()
	
if sexo == 'M':
	print('Sexo MASCULINO cadastrado com sucesso.')
if sexo == 'F':
	print('Sexo FEMININO cadastrado com sucesso.')

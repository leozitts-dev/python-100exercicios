# Exercício 037 - Conversor de Bases Numéricas
# Escreva um programa em Python que leia um número inteiro qualquer e peça para o usuário escolher qual será a base de conversão: 1 para binário, 2 para octal e 3 para hexadecimal.

num = int(input('Digite um número: '))

print('Escolha a base de conversão:\n[ 1 ]: Binário\n[ 2 ]: Octal\n[ 3 ]: Hexadecimal')

op = int(input('Sua opção: '))

if op == 1:
	print(f'{num} convertido para BINÁRIO é igual a {bin(num)[2:]}')
elif op == 2:
	print(f'{num} convertido para OCTAL é igual a {oct(num)[2:]}')
elif op == 3:
	print(f'{num} convertido para HEXADECIMAL é igual a {hex(num)[2:]}')
else:
	print('Opcão inválida! Tente novamente.')

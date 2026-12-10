# Exercício 053 - Detector de Palíndromo
# Crie um programa que leia uma frase qualquer e diga se ela é um palíndromo, desconsiderando os espaços.

frase = str(input('Digite uma frase:\n')).strip().upper()
palavras = frase.split()
junto = ''.join(palavras)
inverso = ''

for i in range(len(junto) - 1, -1, -1):
	inverso = inverso + junto[i]
	
print(f'O inverso de {junto} é {inverso}')
	
if inverso == junto:
	print('Temos um Palíndromo!')
else:
	print('A frase digitada não é um Palíndromo.')

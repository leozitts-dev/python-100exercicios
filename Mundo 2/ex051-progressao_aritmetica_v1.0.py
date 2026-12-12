# Exercício 051 - Progressão Aritmética V1.0
# Desenvolva um programa que leia o primeiro termo e a razão de uma Progressão Aritmética. No final, mostre os 10 primeiros termos dessa progressão.

print('=' * 30)
print('10 Primeiros Termos de uma PA')
print('=' * 30)

primeiro = int(input('Digite o primeiro termo: '))
razao = int(input('Razão: '))
decimo = primeiro + (10 - 1) * razao

for i in range(primeiro,decimo + razao,razao):
	print(i, end=' ')

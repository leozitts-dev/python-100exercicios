# Exercício 050 - Soma dos pares
# Desenvolva um programa que leia seis números inteiros e mostre a soma apenas daqueles que forem pares. Se o valor digitado for ímpar, desconsidere-o.

cont = 0
soma = 0

for i in range(1,7):
	n = int(input(f'Digite o {i}⁰ número: '))
	if n % 2 == 0:
		cont = cont + 1
		soma = soma + n
		
if cont != 0:
	print(f'Você digitou {cont} números PARES.\nA soma entre eles ê igual a {soma}')

else:
	print('Você digitou apenas números ÍMPARES.')

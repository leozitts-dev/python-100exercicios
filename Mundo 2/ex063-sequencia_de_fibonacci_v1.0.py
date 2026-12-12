# Exercício 063 - Sequência de Fibonacci V1.0
# Escreva um programa que leia um número N inteiro qualquer e mostre na tela os N primeiros elementos de uma Sequência de Fibonacci.
# Exemplo: 0 -> 1 -> 1 -> 2 -> 3 -> 5 -> 8

print('-=-' * 10)
print('Sequência de Fibonacci')
print('-=-' * 10)

while True:
	try:
		n = int(input('Quantos termos você quer mostrar? '))
		if n <= 0:
			print('Digite um valor positivo para ser exibido!')
			print('~' * 30)
		else:
			break
	except ValueError:
		print('O que você digitou não é um número.\nPara continuar, digite um número.')
		print('~' * 30)
		
t1 = 0
t2 = 1
print ('~' * 30)
cont = 1

while cont <= n:
	print(t1, end='  ')
	t3 = t1 + t2
	t1 = t2
	t2 = t3
	cont = cont + 1
print('')
print('~' * 30)

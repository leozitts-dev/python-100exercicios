# Exercício 059 - Criando um Menu de Opções
# Crie um programa que leia dois valores e mostre um menu na tela:
# [ 1 ] Somar
# [ 2 ] Multiplicar
# [ 3 ] Maior valor
# [ 4 ] Novos valores
# [ 5 ] Sair do programa
# Seu programa deverá realizar a operação solicitada em cada caso.

from time import sleep

n1 = int(input('Primeiro valor: '))
n2 = int(input('Segundo valor: '))
op = 0

while op != 5:
	print('''>>>>> O que você gostaria de fazer?
[ 1 ] Somar
[ 2 ] Multiplicar
[ 3 ] Maior valor
[ 4 ] Novos valores
[ 5 ] Sair do programa''')
	op = int(input('>>>>> Qual é a sua opção? '))
	if op == 1:
		soma = n1 + n2
		print(f'A soma entre {n1} + {n2} é igual a {soma}')
		print('-=-' * 10)
		sleep(2)
	elif op == 2:
		produto = n1 * n2
		print(f'O resultado de  {n1} x {n2} é igual a {produto}')
		print('-=-' * 10)
		sleep(2)
	elif op == 3:
		if n1 > n2:
			maior = n1
		else:
			maior = n2
		print(f'Entre {n1} e {n2} o maior valor é {maior}')
		print('-=-' * 10)
		sleep(2)
	elif op == 4:
		print('>>>>> Informe os novos valores')
		n1 = int(input('Primeiro valor: '))
		n2 = int(input('Segundo valor: '))
		print('-=-' * 10)
		sleep(2)
	elif op == 5:
		print('Finalizando...')
		sleep(1)
	else:
		print('Opção inválida! Tente novamente')
		print('-=-' * 10)
print('-=-' * 10)
print('Programa finalizado.\nVolte sempre.')

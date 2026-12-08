# Exercício 045 - GAME: Pedra Papel e Tesoura
# Crie um programa que faça o computador jogar Jokenpô com você.

from random import randint
from time import sleep

itens = ('Pedra', 'Papel', 'Tesoura')

computador = randint(0, 2)

print('''SUAS OPÇÕES
[ 0 ] PEDRA
[ 1 ] PAPEL
[ 2 ] TESOURA''')

jogador = int(input('Qual a sua jogada? '))

print('JO')
sleep(1)
print('KEN')
sleep(1)
print('PÔ!!!')

print('-=' * 10)
print(f'O computador jogou {(itens[computador])}')
print(f'Você jogou {(itens[jogador])}')
print('-=' * 10)

if computador == 0:
	if jogador == 0:
		print('EMPATE!')
	elif jogador == 1:
		print('VOCÊ VENCEU!')
	elif jogador == 2:
		print('O COMPUTADOR VENCEU!')
	else:
		print('JOGADA INVÁLIDA!')

elif computador == 1:
	if jogador == 0:
		print('O COMPUTADOR VENCEU!')
	elif jogador == 1:
		print('EMPATE!')
	elif jogador == 2:
		print('VOCÊ VENCEU!')
	else:
		print('JOGADA INVÁLIDA!')

elif computador == 2:
	if jogador == 0:
		print('VOCÊ VENCEU!')
	elif jogador == 1:
		print('O COMPUTADOR VENCEU!')
	elif jogador == 2:
		print('EMPATE!')
	else:
		print('JOGADA INVÁLIDA!')

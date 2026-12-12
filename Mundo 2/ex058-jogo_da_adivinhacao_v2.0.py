# Exercício 058 - Jogo da Adivinhação V2.0
# Melhore o jogo do EXERCÍCIO 28 onde o computador vai "pensar" em um número entre 0 e 10. Só que agora o jogador vai tentar adivinhar até acertar, mostrando no final quantos palpites foram necessários para vencer.

from random import randint
from time import sleep

computador = randint(0,10)
acertou = False
palpites = 0

print('-=-' * 13)
print('Vou pensar em um número entre 0 e 10. \nTente adivinhar...')
print('-=-' * 13)

while not acertou:
	jogador = int(input('Em qual número eu pensei? '))
	palpites = palpites + 1
	print('PROCESSANDO...')
	sleep(2)
	if jogador == computador:
		acertou = True
	else:
		if jogador < computador:
			print('Mais... Tente mais uma vez.')
		elif jogador > computador:
			print('Menos... Tente mais uma vez.')
print(f'Acertou com {palpites} tentativas. Parabéns!!!')

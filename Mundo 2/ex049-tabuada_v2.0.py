# Exercício 049 - Tabuada V2.0
# Refaça o desafio 009, mostrando a tabuada de um número que o usuário escolher, só que agora utilizando um laço for.

n = int(input('Qual número você quer verificar a tabuada?\nSua resposta: '))

print('-' * 15)

for i in range(1,11):
	print(f'{n} x {i:2} = {n * i}')

print('-' * 15)

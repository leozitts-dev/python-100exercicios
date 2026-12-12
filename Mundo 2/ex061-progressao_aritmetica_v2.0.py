# Exercício 061 - Progressão Aritmética V2.0
# Refaça o EXERCÍCIO 51, lendo o primeiro termo e a razão de uma Progressão Aritmética, mostrando os 10 primeiros termos da progressão usando a estrutura while.

print('=' * 30)
print('10 Primeiros Termos de uma PA')
print('=' * 30)

primeiro = int(input('Digite o primeiro termo: '))
razao = int(input('Razão: '))
termo = primeiro
cont = 1

while cont <= 10:
	print(termo, end=' ')
	termo = termo + razao
	cont = cont + 1

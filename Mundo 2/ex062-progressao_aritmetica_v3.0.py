# Exercício 062 - Progressão Aritmética V3.0
# Melhore o EXERCÍCIO 61, perguntando para o usuário se ele quer mostrar mais alguns termos. O programa encerrará quando ele disser que quer mostrar 0 termos.

print('=' * 30)
print('10 Primeiros Termos de uma PA')
print('=' * 30)

primeiro = int(input('Digite o primeiro termo: '))
razao = int(input('Digite a Razão: '))
termo = primeiro
cont = 1
total = 0
quantos = 10
mais = 'S'
while mais != 'N':
	print('=' * 30)
	total = total + quantos
	while cont <= total:
		print(termo, end=' ')
		termo = termo + razao
		cont = cont + 1
	print('')
	print('-' * 30)
	mais = str(input('Deseja mostrar mais termos? [S/N]: ')).strip().upper()
	if mais == 'S':
		quantos = int(input('Quantos termos deseja mostrar? '))
	if mais == 'N':
		print('-' * 30)
		print(f'Progressão finalizada com {total} termos mostrados.')

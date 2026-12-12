# Exercício 065 - Maior e Menor valores
# Crie um programa que leia vários números inteiros pelo teclado. No final da execução, mostre a média entre todos os valores e qual foi o maior e o menor valor lido. O programa deve perguntar ao usuário se ele quer ou não continuar a digitar valores.

resp = 'S'
soma = 0
quant = 0
media = 0
maior = 0
menor = 0

while resp == 'S':
	num = int(input('Digite um número: '))
	soma = soma + num
	quant = quant + 1
	if quant == 1:
		maior = num
		menor = num
	else:
		if num > maior:
			maior = num
		if num < menor:
			menor = num
	resp = str(input('Quer continuar? [S/N]: ')).strip().upper()
	while resp != 'S' and resp != 'N':
		print('Opção inválida!')
		resp = str(input('Quer continuar? [S/N]: ')).strip().upper()

media = soma / quant

print(f'Você digitou {quant} números e a média entre eles foi {media:.2f}')
print(f'O maior valor foi {maior} e o menor foi {menor}')

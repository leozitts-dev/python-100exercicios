# Exercício 048 - Soma ímpares múltiplos de três
# Calcule a soma entre todos os números ímpares que são múltiplos de três e que se encontram no intervalo de 1 até 500.

soma = 0
cont = 0

print('Os números impares entre 1 e 500 que são divisíveis por 3 são:')

for i in range(1,501,2):
	if i % 3 == 0:
		print(i, end=' ')
		cont = cont + 1
		soma = soma + i
		
print(f'\nA soma de todos os {cont} números é igual a {soma}')

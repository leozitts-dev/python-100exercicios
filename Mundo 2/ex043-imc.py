# Exercício 043 - Índice de Massa Corporal
# Desenvolva uma lógica que leia o peso e a altura de uma pessoa, calcule seu Índice de Massa Corporal (IMC) e mostre seu status, de acordo com a tabela abaixo:
# - IMC abaixo de 18,5: Abaixo do Peso
# - Entre 18,5 e 25: Peso Ideal
# - 25 até 30: Sobrepeso
# - 30 até 40: Obesidade
# - Acima de 40: Obesidade Mórbida

peso = float(input('Quanto você pesa? (kg) \n'))
altura = float(input('Qual a sua altura? (m) \n'))

imc = peso / (altura ** 2)

if imc < 18.5:
	print(f'Seu IMC é {imc} e você está abaixo do peso normal.')
elif imc >= 18.5 and imc <= 25.0:
	print(f'Seu IMC é {imc:.1f} e você está no peso ideal.')
elif imc >= 25.1 and imc <= 30.0:
	print(f'Seu IMC é {imc:.1f} e você está um pouco acima do peso.')
elif imc >= 30.1 and imc <= 40.0:
	print(f'Seu IMC é {imc:.1f} e você está obeso(a).')
elif imc > 40.1:
	print(f'Seu IMC é {imc:.1f} e você está com Obesidade Mórbida. Cuidado!')

# Exercício 039 - Alistamento Militar
# Faça um programa que leia o ano de nascimento de um jovem e informe, de acordo com a sua idade, se ele ainda vai se alistar ao serviço militar, se é a hora exata de se alistar ou se já passou do tempo do alistamento.
# Seu programa também deverá mostrar o tempo que falta ou que passou do prazo.

from datetime import date

print('Qual o seu sexo?\n[ 1 ] Masculino\n[ 2 ] Feminino')
sexo = int(input('Digite: '))

if sexo == 1:
	ano_atual = date.today().year
	ano_nasc = int(input('Ano de nascimento: '))
	idade = ano_atual - ano_nasc

	if idade < 18:
		print(f'Você nasceu no ano de {ano_nasc} e tem {idade} anos em {ano_atual}')
		print(f'Faltam {18 - idade} anos para você alcançar a idade mínima do alistamento.')
		print(f'Seu alistamento será em {ano_atual + (18 - idade)}')
	elif idade == 18:
		print(f'Você nasceu no ano de {ano_nasc} e tem {idade} anos em {ano_atual}.')
		print('Você está na idade exata para o alistamento militar.')
		print('Se aliste IMEDIATAMENTE.')
	elif idade > 18:
		print(f'Você nasceu no ano de {ano_nasc} e tem {idade} anos em {ano_atual}.')
		print(f'Você deveria ter se alistado há {idade - 18} anos')
		print(f'Seu alistamento foi em {ano_atual - (idade - 18)}')
	
elif sexo == 2:
	print('O alistamento obrigatório no Brasil é somente para pessoas do sexo masculino.\nVocê deseja se alistar?\n[ 1 ] Sim\n[ 2 ] Não')
		
	op = int(input('Sua escolha: '))
	if op == 1:
		print('Compareça a Junta Militar de sua cidade para realizar seu alistamento.')
	elif op == 2:
		print('Você escolheu não fazer o alistamento militar.')
	else:
		print('Opcão inválida! Tente novamente.\n')
		
else:
	print('Opcão inválida! Tente novamente.\n')

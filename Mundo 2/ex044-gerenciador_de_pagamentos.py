# Exercício 044 - Gerenciador de Pagamentos
# Elabore um programa que calcule o valor a ser pago por um produto, considerando o seu preço normal e condição de pagamento:
# - À vista dinheiro/cheque: 10% de desconto
# - À vista no cartão: 5% de desconto
# - Em até 2x no cartão: preço formal
# - 3x ou mais no cartão: 20% de juros

print('{:=^40}'.format('LOJA DO ZEZIM'))

preco = float(input('Preço das compras: R$'))

print('''FORMAS DE PAGAMENTO
[ 1 ] À vista em dinheiro/cheque
[ 2 ] À vista no cartão
[ 3 ] Dividir em 2x no Cartão
[ 4 ] Dividir em 3x ou mais no Cartão''')

pag = int(input('Como você vai pagar?\nEscolha: '))

if pag == 1:
	total = preco - (preco * 10 / 100)
	print(f'Você ganhou um desconto de 10%.\nO total a pagar é R${total:.2f}')
elif pag == 2:
	total = preco - (preco * 5 / 100)
	print(f'Você ganhou um desconto de 5%\nO total a pagar é R${total:.2f}')
elif pag == 3:
	parcela = preco / 2
	print(f'Sua compra será parcelada em 2x de R${parcela:.2f} SEM JUROS.\nO total a pagar é R${preco:.2f}')
elif pag == 4:
	total = preco + (preco * 20 / 100)
	vezes = int(input('Em quantas vezes deseja dividir?\n'))
	parcela = total / vezes
	print(f'Sua compra será parcelada em {vezes}x de R${parcela:.2f} com 20% de JUROS.\nO total a pagar é R${total:.2f}')
else:
	print('Opção de pagamento inválida! Tente novamente.')

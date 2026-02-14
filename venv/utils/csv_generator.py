import csv

def gerar_csv(valor_mensal):
	with open('orcamento.csv', 'w', newline='') as file:
		writer = csv.writer(file)
		writer.writerow(['Parcela', 'Valor'])

		for i in range(1, 13):
			valor_formatado = 'R${:.2f}'.format(valor_mensal)
			writer.writerow([f"{i}/12", valor_formatado])

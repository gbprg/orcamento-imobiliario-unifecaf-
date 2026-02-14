from models.imovel import Imovel
from services.orcamento_service import OrcamentoService
from utils.csv_generator import gerar_csv

def main():
	print("=== ORÇAMENTO R.M IMOBILIÁRIA ===")

	tipos_validos = ["apartamento", "casa", "estudio"]
	while True:
		tipo = input("Tipo do imóvel (apartamento/casa/estudio): ").lower()
		if tipo in tipos_validos:
			break
		else:
			print("Tipo inválido. Escolha entre apartamento, casa ou estudio.")

	while True:
		try:
			quartos = int(input("Número de quartos: "))
			if quartos >= 1:
				break
			else:
				print("O número de quartos deve ser no mínimo 1.")
		except ValueError:
			print("Digite um número válido.")

	while True:
		try:
			vagas = int(input("Número de vagas: "))
			if vagas >= 0:
				break
			else:
				print("O número de vagas não pode ser negativo.")
		except ValueError:
			print("Digite um número válido.")

	while True:
		resposta = input("Possui crianças? (s/n): ").lower()
		if resposta in ["s", "n"]:
			possui_criancas = resposta == "s"
			break
		else:
			print("Digite apenas 's' para sim ou 'n' para não.")

	imovel = Imovel(tipo, quartos, vagas, possui_criancas)
	service = OrcamentoService()

	valor_mensal = service.calcular_aluguel(imovel)

	while True:
		try:
			parcelas = int(input("Parcelar contrato em até 5x. Quantas parcelas? "))
			if 1 <= parcelas <= 5:
				break
			else:
				print("As parcelas devem estar entre 1 e 5.")
		except ValueError:
			print("Digite um número válido.")

	valor_parcela = service.parcelar_contrato(parcelas)

	print("\n=== RESULTADO ===")
	print(f"Valor mensal: R$ {valor_mensal:.2f}")
	print(f"Taxa de contrato: R$ 2000,00")
	print(f"Parcelado em: R$ {valor_parcela:.2f} x {parcelas}")
	print(f"\nTotal anual do aluguel: R$ {valor_mensal * 12:.2f}")

	gerar_csv(valor_mensal)
	print("Arquivo CSV gerado com sucesso!")

    
if __name__ == "__main__":
	main()

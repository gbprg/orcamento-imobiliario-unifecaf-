class OrcamentoService:
	VALOR_CONTRATO = 2000

	def calcular_aluguel(self, imovel):
		valor = 0

		if imovel.tipo == "apartamento":
			valor = 700

			if imovel.quartos == 2:
				valor += 200

			if not imovel.possui_criancas:
				valor *= 0.95 

			valor += imovel.vagas * 300

		elif imovel.tipo == "casa":
			valor = 900

			if imovel.quartos == 2:
				valor += 250

			valor += imovel.vagas * 300

		elif imovel.tipo == "estudio":
			valor = 1200

			if imovel.vagas >= 2:
				valor += 250
				if imovel.vagas > 2:
					valor += (imovel.vagas - 2) * 60

		return round(valor, 2)

	def parcelar_contrato(self, parcelas):
		if parcelas > 5:
			parcelas = 5

		valor_parcela = self.VALOR_CONTRATO / parcelas
		return round(valor_parcela, 2)

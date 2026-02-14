class Imovel:
	def __init__(self, tipo, quartos=1, vagas=0, possui_criancas=False):
		self.tipo = tipo.lower()
		self.quartos = quartos
		self.vagas = vagas
		self.possui_criancas = possui_criancas

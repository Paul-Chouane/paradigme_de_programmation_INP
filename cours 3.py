class CompteSimple:
	"""gère un compte banquère simplifier"""
	def __init__(self, titulaire, solde_initial=0):
		self.solde = solde_initial
		self.titulaire = titulaire

	def crediter(self, amount):
		if amount < 0:
			raise ValueError("On ne peut créditer qu'une valeur positive")
		self.solde += amount

	def debiter(self, amount):
		if amount < 0:
			raise ValueError("On ne peut débiter qu'une valeur positive")
		self.solde -= amount

class Personne:
	"""class de données, represente une personne"""
	def __init__(self, nom, prenom):
		self.nom = nom
		self.prenom = prenom

class Banque:
	"""gère plusieurs compte"""
	def __init__(self, nom):
		self.nom = nom
		self.clients = []

	def nouveau_client(self, client):
		self.clients.append(client)

class CompteCourant(CompteSimple):
	"""extention de CompteSimple avec un historique des transaction"""
	def __init__(self, titulaire, solde_initial=0):
		self.super().__init__(titulaire, solde_initial)
		self.historique = [solde_initial]

	def crediter(self, amount):
		self.super().crediter(amount)
		self.historique.append(amount)

	def debiter(self, amount):
		self.super().debiter(amount)
		self.historique.append(-amount)

	def editer_relever(self):
		print(self.historique)

if __name__=="__main__":
	print("ewww")
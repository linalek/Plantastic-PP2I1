# API Documentation

## Files

- `back.py` : Blueprint de l'API
	- POST /api/solve :
		-> Entrées (EN JSON !!!!!!!!!!!!!!!!!!!!!!!!!!!!):
			1. Liste de tuples donnant les sommets d'un polygone qui est la zone cultivable
			2. Liste d'entiers représentants les "ids" des graines correspondant aux plantes que l'on veut planter
		-> Sortie :
			1. Liste de la longueur de la liste de graine associant avec une correspondance 1-to-1 une position dans la zone cultivable si une solution est trouvée
			2. Une liste vide sinon
- `solver.py` : Contient la classe `Solver` qui s'initialise avec les données d'entrées de l'API
	- Méthode `solve` :
		-> Entrées : Aucune
		-> Sortie :
			1. La sortie de l'API
- `exceptions.py` : Liste de classes héritant de `Exception` pour avoir des erreurs customisées plus faciles à lire

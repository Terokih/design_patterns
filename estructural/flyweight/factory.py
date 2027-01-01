"""
La Fábrica flyweight gestiona un grupo de objetos flyweight existentes.
Con la fábrica, los clientes no crean objetos flyweight directamente.
En lugar de eso, invocan a la fábrica, pasándole partes del estado
intrínseco del objeto flyweight deseado. La fábrica revisa objetos
flyweight creados previamente y devuelve uno existente que coincida con
los criterios de búsqueda, o bien crea uno nuevo si no encuentra nada.
"""

from flyweight import ChessPieceFlyweight


class ChessPieceFactory:
	_flyweights = {}

	@classmethod
	def get_flyweight(cls, name, color):
		key = (name, color)

		if key not in cls._flyweights:
			cls._flyweights[key] = ChessPieceFlyweight(name, color)

		return cls._flyweights[key]

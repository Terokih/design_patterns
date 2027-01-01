"""
La clase Flyweight contiene la parte del estado del objeto original que
pueden compartir varios objetos. El mismo objeto flyweight puede
utilizarse en muchos contextos diferentes. El estado almacenado dentro
de un objeto flyweight se denomina intrínseco, mientras que al que se
pasa a sus métodos se le llama extrínseco.
"""


class ChessPieceFlyweight:
	def __init__(self, name, color):
		self.name = name
		self.color = color

	def display(self, position):
		print(f"Displaying {self.name} {self.color} at position {position}")

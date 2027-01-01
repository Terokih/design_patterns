"""
Contiene la clase base del producto que se va a construir de manera paso a paso.
"""


class Pizza:
	def __init__(self):
		self.dough = None
		self.sauce = None
		self.topping = None

	def __str__(self):
		return f"Masa: {self.dough}, Salsa: {self.sauce}, Topping: {self.topping}"

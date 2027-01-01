"""
Contiene la interfaz/clase base del builder y sus subclases
(como MargaritaBuilder) que configuran los componentes concretos de la receta.
"""

from pizza import Pizza


class PizzaBuilder:
	def set_dough(self):
		pass

	def set_sauce(self):
		pass

	def set_topping(self):
		pass


class MargaritaBuilder(PizzaBuilder):
	def __init__(self):
		self.pizza = Pizza()

	def set_dough(self):
		# En proyectos reales se puede usar un Enum
		self.pizza.dough = "regular"

	def set_sauce(self):
		self.pizza.sauce = "tomate"

	def set_topping(self):
		self.pizza.topping = "queso mozzarella"

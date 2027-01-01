"""
Representa el Director, encargado de dirigir la
secuencia exacta de construcción del objeto utilizando un builder
"""

from pizza_builder import MargaritaBuilder


class Cook:
	@staticmethod
	def make_pizza(builder):
		builder.set_dough()
		builder.set_sauce()
		builder.set_topping()
		return builder.pizza

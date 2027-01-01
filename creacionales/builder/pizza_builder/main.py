"""
Representa el código cliente que utiliza al director (Cook)
 y un builder concreto (MargaritaBuilder) para instanciar la pizza final.
"""

from cook import Cook
from pizza_builder import MargaritaBuilder

if __name__ == "__main__":
	# Instanciamos el builder
	margarita_builder = MargaritaBuilder()

	# Usamos el director para construir y obtener la pizza
	pizza = Cook.make_pizza(margarita_builder)

	# Imprimimos la representación de la pizza
	print(pizza)

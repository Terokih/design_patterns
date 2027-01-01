"""
El patrón Facade proporciona un práctico acceso a una parte específica
de la funcionalidad del subsistema. Sabe a dónde dirigir la petición
del cliente y cómo operar todas las partes móviles.
"""

from subsystem1 import Inventory
from subsystem2 import Payment
from subsystem3 import Shipping


class OnlineShoppingFacade:
	def __init__(self):
		self.inventory = Inventory()
		self.payment = Payment()
		self.shipping = Shipping()

	def place_order(self, user_id, product_id, amount):
		# Unifica el flujo de trabajo de los subsistemas
		if self.inventory.check_inventory(product_id) and self.payment.process_payment(
			user_id, amount
		):
			return self.shipping.check_shipping(product_id, user_id)
		else:
			print("Unable to place order")
			return False

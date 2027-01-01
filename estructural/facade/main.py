from facade import OnlineShoppingFacade

if __name__ == "__main__":
	shop = OnlineShoppingFacade()

	# El cliente no necesita saber cómo funcionan internamente los subsistemas
	order_status = shop.place_order(user_id="123", product_id="456", amount=100)
	print(f"Resultado de la orden: {order_status}")

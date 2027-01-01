"""
El Cliente calcula o almacena el estado extrínseco de los objetos
flyweight. Desde la perspectiva del cliente, un flyweight es un objeto
plantilla que puede configurarse durante el tiempo de ejecución pasando
información contextual dentro de los parámetros de sus métodos.
"""

from factory import ChessPieceFactory

if __name__ == "__main__":
	# Solicitamos dos piezas idénticas a la fábrica
	piece1 = ChessPieceFactory.get_flyweight("Rook", "Black")
	piece2 = ChessPieceFactory.get_flyweight("Rook", "Black")

	# Verificamos si apuntan exactametne a la misma instancia en memoria
	print(f"¿piece1 es idéntica a piece2?: {piece1 is piece2}")

	# Dibujamos el mismo objeto reutilizado en distintas posiciones extrínsecas
	piece1.display("A8")
	piece2.display("H8")

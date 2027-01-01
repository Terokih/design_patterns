# Componente Concreto es una clase de objetos envueltos.
# Define el comportamiento básico, que los decoradores pueden alterar.

from component import Text


class PlainText(Text):
	def __init__(self, text: str):
		self.text = text

	def render(self):
		return self.text

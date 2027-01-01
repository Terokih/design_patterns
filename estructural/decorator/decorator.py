# La clase Decoradora Base tiene un campo para referenciar un objeto envuelto.
# El tipo del campo debe declararse como la interfaz del componente para que
# pueda contener tanto los componentes concretos como los decoradores. La
# clase decoradora base delega todas las operaciones al objeto envuelto.
from component import Text


class TextDecorator(Text):
	def __init__(self, text_component: Text):
		self.text_component = text_component

	def render(self):
		return self.text_component.render()

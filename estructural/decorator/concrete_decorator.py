# Los Decoradores Concretos definen funcionalidades
# adicionales que se pueden añadir dinámicamente a
# los componentes. Los decoradores concretos sobrescriben
# métodos de la clase decoradora base y ejecutan su
# comportamiento, ya sea antes o después de invocar al método padre.

from decorator import TextDecorator


class HTMLDecorator(TextDecorator):
	def render(self):
		return f"<html>{super().render()}</html>"

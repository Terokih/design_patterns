# El Componente declara la interfaz común tanto para
# wrappers como para objetos envueltos.
from abc import ABC, abstractmethod


class Text(ABC):
	@abstractmethod
	def render(self):
		pass

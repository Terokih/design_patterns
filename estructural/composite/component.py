"""
La interfaz Componente describe operaciones que son comunes
a elementos simples y complejos del árbol.
"""

from abc import ABC, abstractmethod


class FileSystemComponent(ABC):
	@abstractmethod
	def show_details(self):
		pass

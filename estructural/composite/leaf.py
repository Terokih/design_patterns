"""
La Hoja es un elemento básico de un árbol que no tiene subelementos.

Normalmente, los componentes de la hoja acaban realizando la
mayoría del trabajo real, ya que no tienen a nadie a quien delegarle
el trabajo.
"""

from component import FileSystemComponent


class File(FileSystemComponent):
	def __init__(self, name):
		self.name = name

	def show_details(self):
		print(f"File: {self.name}")

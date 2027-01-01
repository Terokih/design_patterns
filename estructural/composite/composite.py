"""
El Contenedor (también llamado compuesto) es un elemento que
tiene subelementos: hojas u otros contenedores. Un
contenedor no conoce las clases concretas de sus hijos.
Funciona con todos los subelementos únicamente a través de
la interfaz componente.

Al recibir una solicitud, un contenedor delega el trabajo a
sus subelementos, procesa los resultados intermedios y
devuelve el resultado final al cliente.
"""

from component import FileSystemComponent


class Directory(FileSystemComponent):
	def __init__(self, name):
		self.name = name
		self.children = []

	def add(self, child):
		self.children.append(child)

	def remove(self, child):
		self.children.remove(child)

	def show_details(self):
		print(f"Directory: {self.name}")
		for child in self.children:
			child.show_details()

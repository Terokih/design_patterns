"""
El Cliente funciona con todos los elementos a través de la
interfaz componente. Como resultado, el cliente puede
funcionar de la misma manera tanto con elementos simples
como complejos del árbol.
"""

from composite import Directory
from leaf import File

if __name__ == "__main__":
	# Creación de objetos individuales (hojas)
	file1 = File("file1.txt")
	file2 = File("file2.txt")

	# Creación de un objeto compuesto (directorio) y adición de hijos
	directory1 = Directory("directory1")
	directory1.add(file1)
	directory1.add(file2)

	# Mostrar la jerarquía completa
	directory1.show_details()

# El Cliente puede envolver componentes en varias capas de decoradores,
# siempre y cuando trabajen con todos los objetos a través de la
# interfaz del componente.
from concrete_component import PlainText
from concrete_decorator import HTMLDecorator

if __name__ == "__main__":
	plain_text = PlainText("Hola mundo")

	# Texto sin decorar
	print("Texto original (sin decorar):")
	print(plain_text.render())

	# Texto decorado con HTML
	print("\nTexto decorado:")
	html_text = HTMLDecorator(plain_text)
	print(html_text.render())

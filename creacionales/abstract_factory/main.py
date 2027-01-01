from concrete_factory import DarkFactory, LightFactory


def client_code(factory):
	button = factory.create_button()
	textbox = factory.create_textbox()

	button.paint()
	textbox.paint()


if __name__ == "__main__":
	print("--- Probando Interfaz Oscura ---")
	client_code(DarkFactory())

	print("\n--- Probando Interfaz Clara ---")
	client_code(LightFactory())

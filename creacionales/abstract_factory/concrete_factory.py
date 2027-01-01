from abstract_factory import Button, Textbox, UIAbstractFactory


class DarkButton(Button):
	def paint(self):
		print("Botón oscuro")


class DarkTextbox(Textbox):
	def paint(self):
		print("Textbox oscuro")


class LightButton(Button):
	def paint(self):
		print("Botón claro")


class LightTextbox(Textbox):
	def paint(self):
		print("Textbox claro")


class DarkFactory(UIAbstractFactory):
	def create_button(self):
		return DarkButton()

	def create_textbox(self):
		return DarkTextbox()


class LightFactory(UIAbstractFactory):
	def create_button(self):
		return LightButton()

	def create_textbox(self):
		return LightTextbox()

from command import CopyCommand, PasteCommand
from invoker import Button
from receiver import TextEditor

if __name__ == "__main__":
	# Instanciamos el receptor (editor de texto)
	editor = TextEditor()

	# Creamos los comandos vinculando el receptor
	copy_command = CopyCommand(editor)
	paste_command = PasteCommand(editor)

	# Creamos los invocadores (botones) asignando sus comandos correspondientes
	copy_button = Button(copy_command)
	paste_button = Button(paste_command)

	# Simulamos la interacción con la interfaz
	copy_button.press()
	paste_button.press()

from context import MusicPlayer


def main():
	player = MusicPlayer()

	# Primera presión: estando en Stop, pasa a Playing
	player.press_play()

	# Segunda presión: estando en Playing, pasa a Paused
	player.press_play()

	# Tercera presión: estando en Paused, pasa a Playing
	player.press_play()


if __name__ == "__main__":
	main()

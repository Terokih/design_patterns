from state import StopState


class MusicPlayer:
	def __init__(self):
		# Estado inicial del reproductor
		self.state = StopState()

	def press_play(self):
		# Delegamos la acción al estado actual pasándole la instancia del reproductor
		self.state.press_play(self)

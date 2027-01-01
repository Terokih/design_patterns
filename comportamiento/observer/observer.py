"""
La interfaz Suscriptora declara la interfaz de
notificación. En la mayoría de los casos,
consiste en un único método actualizar. El
método puede tener varios parámetros que
permitan al notificador pasar algunos detalles
del evento junto a la actualización.
"""


class TemperatureDisplay:
	def update(self, temperature):
		print(f"Current temperature: {temperature} °C")

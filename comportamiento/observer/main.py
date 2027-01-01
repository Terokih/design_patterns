"""
El Cliente crea objetos tipo notificador y
suscriptor por separado y después registra a
los suscriptores para las actualizaciones del
notificador.
"""

from observer import TemperatureDisplay
from subject import WeatherStation

if __name__ == "__main__":
	# Instanciamos el sujeto (estación del clima) y el observador
	weather_station = WeatherStation()
	display = TemperatureDisplay()

	# Suscribimos el observador a la estación del clima
	weather_station.register_observer(display)

	# Simulación de cambios de estado (temperatura)
	weather_station.set_temperature(20)
	weather_station.set_temperature(30)
	weather_station.set_temperature(40)

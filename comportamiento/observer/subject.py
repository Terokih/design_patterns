"""
El Notificador envía eventos de interés a otros
objetos. Esos eventos ocurren cuando el
notificador cambia su estado o ejecuta algunos
comportamientos. Los notificadores contienen
una infraestructura de suscripción que permite
a nuevos y antiguos suscriptores abandonar la
lista.
"""


class WeatherStation:
	def __init__(self):
		self._observers = []
		self._temperature = 0

	def register_observer(self, observer):
		self._observers.append(observer)

	def remove_observer(self, observer):
		self._observers.remove(observer)

	def notify_observers(self):
		for observer in self._observers:
			observer.update(self._temperature)

	def set_temperature(self, temperature):
		self._temperature = temperature
		self.notify_observers()

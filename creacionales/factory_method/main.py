from vehicle_factory.client_code import client_vehicle
from vehicle_factory.concrete_factory import CarFactory, TruckFactory

if __name__ == "__main__":
	# Instanciamos las fábricas concretas y ejecutamos el código cliente
	client_vehicle(CarFactory(), "Sedan")
	client_vehicle(TruckFactory(), "Remolque")

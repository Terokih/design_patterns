def client_vehicle(factory, vehicle_type):
	vehicle = factory.get_vehicle(vehicle_type)
	print(vehicle.deliver())

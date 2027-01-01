from handler import LevelOneSupportHandler, LevelTwoSupportHandler
from request import Request

if __name__ == "__main__":
	# Construcción de la cadena: Level 1 -> Level 2 -> None
	level_two_handler = LevelTwoSupportHandler(next_handler=None)
	level_one_handler = LevelOneSupportHandler(next_handler=level_two_handler)

	# 1. Probamos con una solicitud de Nivel 1
	request_lvl1 = Request(level=1)
	level_one_handler.handle_request(request_lvl1)

	# 2. Probamos con una solicitud de Nivel 2 (es enviada a LevelOne pero resuelta por LevelTwo)
	request_lvl2 = Request(level=2)
	level_one_handler.handle_request(request_lvl2)

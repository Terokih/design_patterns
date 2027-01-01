from abstraction import Circle
from implementor import RasterRenderer, VectorRenderer

if __name__ == "__main__":
	# Instanciamos los motores de renderizado
	vector_renderer = VectorRenderer()
	raster_renderer = RasterRenderer()

	# Misma figura (Círculo), distintos comportamientos de renderizado
	vector_circle = Circle(vector_renderer, radius=5)
	raster_circle = Circle(raster_renderer, radius=5)

	# Dibujar usando el renderizador vectorial
	vector_circle.draw()

	# Dibujar usando el renderizador rasterizado
	raster_circle.draw()

from abc import ABC, abstractmethod

from implementor import Renderer


class Shape(ABC):
	def __init__(self, renderer: Renderer):
		self.renderer = renderer

	@abstractmethod
	def draw(self):
		pass

	@abstractmethod
	def resize(self, factor):
		pass


class Circle(Shape):
	def __init__(self, renderer: Renderer, radius: float):
		super().__init__(renderer)
		self.radius = radius

	def draw(self):
		self.renderer.render_shape("Circle")

	def resize(self, factor: float):
		self.radius *= factor

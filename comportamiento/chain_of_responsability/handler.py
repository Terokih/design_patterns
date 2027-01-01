from abc import ABC, abstractmethod


class SupportHandler(ABC):
	def __init__(self, next_handler=None):
		self.next_handler = next_handler

	@abstractmethod
	def handle_request(self, request):
		pass


class LevelOneSupportHandler(SupportHandler):
	def handle_request(self, request):
		if request.level == 1:
			print("Level One Support has resolved the issue")
		elif self.next_handler:
			self.next_handler.handle_request(request)


class LevelTwoSupportHandler(SupportHandler):
	def handle_request(self, request):
		if request.level == 2:
			print("Level Two Support has resolved the issue")
		elif self.next_handler:
			self.next_handler.handle_request(request)

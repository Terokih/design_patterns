import csv
import json


class JsonDataHandler:
	@staticmethod
	def load_data(file_path):
		with open(file_path, "r") as file:
			return json.load(file)


class CsvDataHandler:
	@staticmethod
	def load_data(file_path):
		with open(file_path, mode="r", newline="") as file:
			return list(csv.DictReader(file))

from adapters import CsvToJsonAdapter
from data_handlers import CsvDataHandler, JsonDataHandler


def load_and_display_data(data_handler, file_path):
	data = data_handler.load_data(file_path)
	print(data)


if __name__ == "__main__":
	json_path = "data/sample_data.json"
	csv_path = "data/sample_data.csv"

	print("--- Carga directa desde JSON ---")
	json_handler = JsonDataHandler()
	load_and_display_data(json_handler, json_path)

	print("\n--- Carga desde CSV usando Adapter a JSON ---")
	csv_handler = CsvDataHandler()
	csv_adapter = CsvToJsonAdapter(csv_handler)
	load_and_display_data(csv_adapter, csv_path)

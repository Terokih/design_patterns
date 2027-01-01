from context import PaymentProcessor
from strategy import FixedCommission, PercentageCommission

if __name__ == "__main__":
	# Procesar pago con comisión fija
	fixed_strategy = FixedCommission()
	processor_fixed = PaymentProcessor(fixed_strategy)
	result_fixed = processor_fixed.process_payment(100)
	print(f"Comisión fija: {result_fixed}")

	# Procesar pago con comisión por porcentaje (5%)
	percentage_strategy = PercentageCommission()
	processor_percentage = PaymentProcessor(percentage_strategy)
	result_percentage = processor_percentage.process_payment(100)
	print(f"Comisión por porcentaje: {result_percentage}")

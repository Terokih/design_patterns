from concrete_prototype import SystemConfigPrototype


def main():
	config = {"OS": "Linux", "Version": "Ubuntu 18.04"}

	original_config = SystemConfigPrototype(config)
	cloned_config = original_config.clone()

	print("Original Config: {}".format(original_config.configuration))
	print("Cloned Config: {}".format(cloned_config.configuration))

	print(original_config is cloned_config)


if __name__ == "__main__":
	main()

import json
import yaml

def read_json():
    with open("config.json", "r") as file:
        return json.load(file)

def read_yaml():
    with open("config.yaml", "r") as file:
        return yaml.safe_load(file)

def show_config(data):
    print("\n=== APP CONFIG ===")
    print("App Name:", data["app"]["name"])
    print("Version:", data["app"]["version"])
    print("Environment:", data["environment"])

    print("\n=== DATABASE ===")
    print("Host:", data["database"]["host"])
    print("Port:", data["database"]["port"])

# Choose source
choice = input("Read from (json/yaml): ")

if choice == "json":
    config = read_json()
elif choice == "yaml":
    config = read_yaml()
else:
    print("Invalid choice ❌")
    exit()

show_config(config)

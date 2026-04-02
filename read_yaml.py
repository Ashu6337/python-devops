import yaml

with open("config.yaml", "r") as file:
    data = yaml.safe_load(file)

print("App Name:", data["app"]["name"])
print("Version:", data["app"]["version"])
print("Environment:", data["environment"])

print("\nDatabase Details:")
print("Host:", data["database"]["host"])
print("Port:", data["database"]["port"])

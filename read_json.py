import json

with open("config.json", "r") as file:
    data = json.load(file)

print("App Name:", data["app"]["name"])
print("Version:", data["app"]["version"])
print("Environment:", data["environment"])
print("host :",data["database"]["host"])
print("port :",data["database"]["port"])


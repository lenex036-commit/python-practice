components = [
    {"name": "Motor", "power": 5.5},
    {"name": "Transformer", "power": 15},
    {"name": "Generator", "power": 10}
]

total_power = 0
highest_power=0
highest_component=""

for component in components:
    total_power = total_power + component["power"]
    
    if component["power"] >highest_power:
        highest_power=component["power"]
        highest_component=component["name"]

print("TOTAL POWER:", total_power, "kW")
print("HIGHEST POWER:", highest_power, "kW")
print("HIGHEST COMPONENT:", highest_component)
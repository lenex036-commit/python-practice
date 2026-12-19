components = [
    {"name": "Motor", "power": 5.5},
    {"name": "Transformer", "power": 15},
    {"name": "Generator", "power": 10}
]

total_power = 0

for component in components:
    total_power = total_power + component["power"]

print("TOTAL POWER:", total_power, "kW")
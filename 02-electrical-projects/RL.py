components = [
    {"name": "Motor", "power": 5.5},
    {"name": "Transformer", "power": 15},
    {"name": "Generator", "power": 10},
    {"name": "Pump", "power": 9}
]

total_power = 0
highest_power=0
highest_component=""

for component in components:
    total_power = total_power + component["power"]

    if total_power<10:
        load_status="LOW LOAD"
    elif total_power<=30:
        load_status="MODERATE LOAD"
    else:
        load_status="HIGH LOAD"
    
    if component["power"] >highest_power:
        highest_power=component["power"]
        highest_component=component["name"]

average_power=total_power/len(components)

print("TOTAL POWER:", total_power, "kW")
print("HIGHEST POWER:", highest_power, "kW")
print("HIGHEST COMPONENT:", highest_component)
print("AVERAGE POWER",average_power,"kW")
print("LOAD STATUS:",load_status)

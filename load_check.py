equipment = {
    "motor": {"voltage": 415, "power_kw": 5.5},
    "transformer": {"voltage": 240, "power_kw": 15.0},
    "generator": {"voltage": 240, "power_kw": 10.0},
    "heater": {"voltage": 240, "power_kw": 3.0},
}
equipment["pump"] = {"voltage": 415, "power_kw": 7.5}
equipment.pop("heater")

total_kw = 0

for name, specs in equipment.items():
    voltage = specs.get("voltage", 0)
    power = specs.get("power_kw", 0)
    total_kw += power
    print(f"{name.title()} -> {voltage}V, {power} kW")

print(f"\nTotal connected power: {total_kw} kW")
components = {
    "motor": {
        "power": 5.5,
        "voltage": 415
    },
    "transformer": {
        "power": 10,
        "voltage": 240
    },
    "resistor": {
        "resistance": 220,
        "power_rating": 0.25
    }
}
components["transformer"]["power"] =15
components["transformer"]["phase"] ="single"
components.pop("resistor")
for component, details in components.items():
    print(component)

    for key, value in details.items():
        print(key, ":", value)


print(components)
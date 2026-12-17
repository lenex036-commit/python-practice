components =[
    {"name":"Motor","voltage":415,"power":5.5},
    {"name":"Transformer","voltage":240,"power":15},
    {"name":"Generator","voltage":240,"power":10}
]
total_power=0

for component in components:
    total_power=total_power + component["power"]
    print(component["name"],component["voltage"],"V",component["power"],"kW")

    
    print("TOTAL POWER",total_power,"kW")

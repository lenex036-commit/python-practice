try:
     voltage = float(input("Enter voltage:"))
     current = float(input("Enter current:"))
     power =voltage * current
except ValueError:
     print("ERROR, PLEASE INPUT A NUMBER")
if power>= 2500:
    print("Status: High load warning")
elif power>= 1000: 
    print("Status: Moderate load")
else:
     print("power", power,"W")
     print("Status: Light load")


    
     



temperature_text = input("Enter temperature in Celsius: ")
temperature_celsius = float(temperature_text)
temperature_fahrenheit = (temperature_celsius * 9 / 5) + 32

print(f"Celsius: {temperature_celsius:.2f} C")
print(f"Fahrenheit: {temperature_fahrenheit:.2f} F")

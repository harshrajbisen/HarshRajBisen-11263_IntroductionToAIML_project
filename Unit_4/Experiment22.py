# the humidity is greater than 70 and temp less than 30 weather is rainy
# the humidity is less than 40 and temperature is greater than 40 weather is sunny

h = int(input("Humidity:"))
t = int(input("Temperature:"))

if(h > 70 and t < 30):
    w = "Rainy Season"
elif(h < 40 and t > 30):
    w = "Sunny season"
else:
    w = "cloudy"

print("Humidity:",h)
print(f"Temperature:{t}")
print(f"Predicted Weather: {w}")
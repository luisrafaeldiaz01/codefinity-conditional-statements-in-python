# Given temperature value
temperature = 21
weather_status = 'blank'
outdoor_advice = 'blank'

# Determine weather status
if temperature > 30:
    weather_status = "Hot"
elif temperature >=15 <= 30:
    weather_status = "Warm"
elif temperature >=0 <=14:
    weather_status = "Cool"
else:
    weather_status = "Cold"

# Determine outdoor advice
if weather_status == "Hot":
    outdoor_advice = "Stay hydrated"
if weather_status == "Warm":
    outdoor_advice = "Great weather for a walk"
else:
    outdoor_advice = "Wear a coat"

# Testing the results
print("Weather status:", weather_status)
print("Outdoor advice:", outdoor_advice)
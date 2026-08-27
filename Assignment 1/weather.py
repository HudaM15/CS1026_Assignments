# Name: Huda Mohiuddin
# Date: Tuesday, January 13, 2026
# This program asks for temperature, humidity, and wind speed,
# then calculates and displays the Wind Chill Index and Humidex
# to show how the weather actually feels.

# User inputs
temperature = int(input("Enter temperature (C): "))
relative_humidity = float(input("Enter humidity (0 to 1): "))
wind_speed = int(input("Enter wind speed (km/h): "))

# Calculate wind chill index
wind_chill_index = (13.12
                    + (0.6215 * temperature)
                    - (11.37 * (wind_speed ** 0.16))
                    + (0.3965 * temperature * (wind_speed ** 0.16))
                    )

# Calculate humidex
saturation_vapour_pressure = (6.11 *
                              (10 **
                               ((7.5 * temperature)/(237.3 + temperature))))
actual_vapour_pressure = relative_humidity * saturation_vapour_pressure
humidex = temperature + (0.5555 * (actual_vapour_pressure - 10))

# Output
print(f"\nWind Chill Index: {wind_chill_index:.1f} C")
print(f"Humidex: {humidex:.1f}")

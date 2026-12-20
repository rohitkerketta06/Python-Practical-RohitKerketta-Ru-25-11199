
# Name: Rohit Kerketta
# ERP No.: RU-25-11199
# Unit: 4
# Question Number: 4.3
# Program: NumPy Numerical Weather Analysis

import numpy as np

print("NUMPY NUMERICAL WEATHER ANALYSIS")

rows = int(input("Enter number of days: "))
columns = int(input("Enter number of locations: "))

if rows <= 0 or columns <= 0:
    print("Days and locations must be greater than zero.")

else:
    weather_data = []

    for day in range(rows):
        daily_values = []

        for location in range(columns):
            temperature = float(
                input(
                    f"Enter temperature for Day {day + 1}, "
                    f"Location {location + 1}: "
                )
            )

            daily_values.append(temperature)

        weather_data.append(daily_values)

    temperature_matrix = np.array(weather_data)

    print("\nTemperature Matrix:")
    print(temperature_matrix)

    print("\nOverall Statistics:")
    print("Average Temperature:", np.mean(temperature_matrix))
    print("Maximum Temperature:", np.max(temperature_matrix))
    print("Minimum Temperature:", np.min(temperature_matrix))
    print("Standard Deviation:", np.std(temperature_matrix))

    print("\nAverage Temperature of Each Day:")
    print(np.mean(temperature_matrix, axis=1))

    print("\nAverage Temperature of Each Location:")
    print(np.mean(temperature_matrix, axis=0))

    print("\nMaximum Temperature of Each Day:")
    print(np.max(temperature_matrix, axis=1))

    print("\nMinimum Temperature of Each Location:")
    print(np.min(temperature_matrix, axis=0))

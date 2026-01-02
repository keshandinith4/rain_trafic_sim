import pandas as pd

# Load dataset
data = pd.read_csv("rain_traffic_data.csv")

# Fixed time system
FIXED_GREEN_TIME = 40  # seconds

# Adaptive algorithm
def adaptive_green_time(rain, density):
    if rain == "heavy" and density == "high":
        return 70
    elif rain == "heavy" and density == "low":
        return 50
    elif rain == "medium" and density == "high":
        return 55
    elif rain == "medium" and density == "low":
        return 40
    elif rain == "none" and density == "high":
        return 45
    else:
        return 30

# Simulation parameters
vehicle_arrival_rate = {
    "low": 5,
    "high": 12
}

results = []

for index, row in data.iterrows():
    rain = row["rain_level"]
    density = row["traffic_density"]

    adaptive_time = adaptive_green_time(rain, density)

    vehicles = vehicle_arrival_rate[density]
    fixed_wait = max(0, vehicles * 3 - FIXED_GREEN_TIME)
    adaptive_wait = max(0, vehicles * 3 - adaptive_time)

    results.append([rain, density, fixed_wait, adaptive_wait])

df = pd.DataFrame(results, columns=["Rain", "Density", "Fixed_Wait", "Adaptive_Wait"])

print("\nSimulation Results\n")
print(df)

print("\nAverage Waiting Time")
print("Fixed Time System:", df["Fixed_Wait"].mean())
print("Adaptive System:", df["Adaptive_Wait"].mean())

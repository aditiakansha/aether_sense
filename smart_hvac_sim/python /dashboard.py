import pandas as pd
import matplotlib.pyplot as plt

# Load the logged data
df = pd.read_csv("hvac_log.csv")

# Convert timestamp to datetime
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Map HVAC state to numeric for plotting
df["hvac_numeric"] = df["hvac_state"].map({"STANDBY": 0, "ON": 1})

plt.figure(figsize=(12, 6))

# Plot Temperature
plt.plot(df["timestamp"], df["temperature"], label="Temperature (°C)", color="orange", marker="o")

# Plot Occupancy
plt.scatter(df["timestamp"], df["occupancy"]*df["temperature"].max(), 
            label="Occupancy (scaled)", color="blue", marker="x")

# Plot HVAC State
plt.step(df["timestamp"], df["hvac_numeric"]*df["temperature"].max(), 
         label="HVAC State", color="red", where="post")

plt.xlabel("Time")
plt.ylabel("Temperature / Scaled Values")
plt.title("Smart HVAC System Dashboard")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

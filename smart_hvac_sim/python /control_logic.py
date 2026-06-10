import time
import pandas as pd
from datetime import datetime

from sensor_read import read_occupancy, read_temperature
from ml_model import model  # trained ML model

log_file = "hvac_log.csv"

# Create CSV if not exists
try:
    pd.read_csv(log_file)
except FileNotFoundError:
    df = pd.DataFrame(columns=[
        "timestamp", "occupancy", "temperature", "hvac_state"
    ])
    df.to_csv(log_file, index=False)

for _ in range(20):
    occupancy = read_occupancy()
    temperature = read_temperature()

    current_hour = datetime.now().hour
    ml_input = pd.DataFrame([[temperature, current_hour]],
                            columns=["temperature", "hour"])

    predicted_occupancy = int(model.predict(ml_input)[0])

    # Smart HVAC decision
    if occupancy == 1 or predicted_occupancy == 1:
        hvac_state = "ON"
    else:
        if temperature > 30 or temperature < 18:
            hvac_state = "ON"
        else:
            hvac_state = "STANDBY"

    print(
        f"Occ: {occupancy} | "
        f"Predicted: {predicted_occupancy} | "
        f"Temp: {temperature:.2f}°C | "
        f"HVAC: {hvac_state}"
    )

    log_data = {
        "timestamp": datetime.now(),
        "occupancy": occupancy,
        "temperature": temperature,
        "hvac_state": hvac_state
    }

    df = pd.read_csv(log_file)
    df = pd.concat([df, pd.DataFrame([log_data])], ignore_index=True)
    df.to_csv(log_file, index=False)

    time.sleep(2)

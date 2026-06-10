import serial
import csv
from datetime import datetime

ser = serial.Serial('/dev/cu.usbmodem141011', 9600)
file = open("sensor_data.csv", "w", newline="")
writer = csv.writer(file)

# header
writer.writerow(["timestamp", "temp", "humidity", "sound", "vibration", "tilt"])

print("Logging started... Press CTRL+C to stop")

try:
    while True:
        line = ser.readline().decode().strip()
        if line and "," in line:
            data = line.split(",")
            writer.writerow([datetime.now()] + data)
            print(data)
except KeyboardInterrupt:
    print("Logging stopped")
    file.close()
    ser.close()

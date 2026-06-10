import joblib
import pandas as pd

# Load model
model = joblib.load("occupancy_model.pkl")

print("Model loaded successfully!")

# Define feature names EXACTLY as used during training
feature_names = [
    'S1_Temp','S2_Temp','S3_Temp','S4_Temp',
    'S1_Light','S2_Light','S3_Light','S4_Light',
    'S1_Sound','S2_Sound','S3_Sound','S4_Sound',
    'S5_CO2','S5_CO2_Slope',
    'S6_PIR','S7_PIR'
]

# Example sensor values
sample_values = [[
    23, 24, 22, 23,
    300, 250, 200, 180,
    60, 55, 50, 45,
    600, 2.1,
    1, 0
]]

# Create DataFrame
sample_df = pd.DataFrame(sample_values, columns=feature_names)

# Predict
prediction = model.predict(sample_df)

print("Predicted Occupancy:", prediction[0])

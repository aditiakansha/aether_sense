import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

df = pd.read_csv("hvac_log.csv")

if len(df) < 10:
    print("Not enough data for ML training")
    exit()

df["hour"] = pd.to_datetime(df["timestamp"]).dt.hour

X = df[["temperature", "hour"]]
y = df["occupancy"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

print(f"Occupancy Prediction Accuracy: {accuracy:.2f}")

sample = pd.DataFrame([[26.5, 14]], columns=["temperature", "hour"])
prediction = model.predict(sample)

print("Predicted Occupancy:", int(prediction[0]))

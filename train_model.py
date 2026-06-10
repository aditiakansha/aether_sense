import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

# =============================
# 1. Load Excel (skip first row)
# =============================
file_path = "Occupancy_Estimation copy.xlsx"
df = pd.read_excel(file_path, header=1)

print("Dataset Shape:", df.shape)
print("Columns:\n", df.columns)

# =============================
# 2. Define Target
# =============================
target_column = "Room_Occupancy_Count"

# Drop Date and Time (not useful numerically)
X = df.drop(columns=[target_column, "Date", "Time"])
y = df[target_column]

# =============================
# 3. Train-Test Split
# =============================
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# =============================
# 4. Random Forest with Bootstrap + OOB
# =============================
rf = RandomForestClassifier(
    n_estimators=100,
    bootstrap=True,
    oob_score=True,
    random_state=42,
    n_jobs=-1
)

rf.fit(X_train, y_train)

# =============================
# 5. Evaluate
# =============================
train_accuracy = accuracy_score(y_train, rf.predict(X_train))
test_accuracy = accuracy_score(y_test, rf.predict(X_test))
oob_accuracy = rf.oob_score_

print("\n===== RESULTS =====")
print("Training Accuracy:", train_accuracy)
print("Test Accuracy:", test_accuracy)
print("OOB Accuracy:", oob_accuracy)

print("\nClassification Report:")
print(classification_report(y_test, rf.predict(X_test)))

# =============================
# 6. Feature Importance
# =============================
print("\nFeature Importance:")
for name, importance in zip(X.columns, rf.feature_importances_):
    print(name, ":", importance)

    import joblib

# Save model
joblib.dump(rf, "occupancy_model.pkl")

print("\nModel saved as occupancy_model.pkl")

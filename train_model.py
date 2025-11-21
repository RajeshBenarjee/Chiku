# train_model.py

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score
import joblib
import os

# Load the dataset
df = pd.read_csv("data/gestures.csv", header=None)

# Split into features (X) and labels (y)
X = df.iloc[:, 1:]  # Landmark coordinates (42 values)
y = df.iloc[:, 0]   # Labels (1–10)

# Convert labels to int if they are strings
y = y.astype(int)

# Train-test split (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train a Random Forest Classifier
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate the model
y_pred = model.predict(X_test)
print("\nClassification Report:\n")
print(classification_report(y_test, y_pred))
print(f"Overall Accuracy: {accuracy_score(y_test, y_pred) * 100:.2f}%")

# Save the trained model
os.makedirs("models", exist_ok=True)
joblib.dump(model, "models/hand_gesture_model.pkl")
print("\n Model saved to 'models/hand_gesture_model.pkl'")
    
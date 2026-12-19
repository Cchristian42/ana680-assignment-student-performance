import pickle
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# 1. Load the data
df = pd.read_csv("data/StudentsPerformance.csv")

# 2. Inputs (X) = the 3 scores, target (y) = race/ethnicity
X = df[["math score", "reading score", "writing score"]]
y = df["race/ethnicity"]

# 3. Split the data: 80% to learn from, 20% to test on
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)

# 4. Train the model
model = RandomForestClassifier(n_estimators=200, max_depth=5, random_state=42)
model.fit(X_train, y_train)

# 5. Check the accuracy
acc = accuracy_score(y_test, model.predict(X_test))
print(f"Accuracy: {acc:.4f}")

# 6. Save the model to a file
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)
print("Saved model.pkl")
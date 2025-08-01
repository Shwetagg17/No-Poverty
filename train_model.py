import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

# Load the dataset
df = pd.read_csv("data/poverty_dataset.csv")
X = df.drop("is_poor", axis=1)
y = df["is_poor"]

# One-hot encode categorical columns
X = pd.get_dummies(X)

# Train model
model = RandomForestClassifier()
model.fit(X, y)

# Save the model
pickle.dump(model, open("poverty_model.pkl", "wb"))

print("✅ Model trained and saved successfully!")

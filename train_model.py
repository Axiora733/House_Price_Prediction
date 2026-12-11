
import pandas as pd
import joblib

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor

# Load dataset
df = pd.read_csv("dataset/tamilnadu_cleaned.csv")

# Input features
X = df[
    ["City", "Locality", "Property_Type", "BHK", "Area_sqft"]
]

# Target: Total property price in lakhs
y = df["Price_Lakhs"]

# Preprocessing
preprocessor = ColumnTransformer([
    ("categorical",
     OneHotEncoder(handle_unknown="ignore"),
     ["City", "Locality", "Property_Type"]),

    ("numeric", "passthrough", ["BHK", "Area_sqft"])
])

# Build model
model = Pipeline([
    ("preprocessor", preprocessor),
    ("regressor", RandomForestRegressor(
        n_estimators=200,
        random_state=42
    ))
])

# Train model
model.fit(X, y)

# Save model
joblib.dump(model, "house_price_model.pkl")

print("Model trained successfully!")
print("Training records:", len(X))
print("Model saved successfully!")


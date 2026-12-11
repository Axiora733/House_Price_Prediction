
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

# Load cleaned dataset
df = pd.read_csv("dataset/tamilnadu_cleaned.csv")

# Input features
X = df[
    ["City", "Locality", "Property_Type", "BHK", "Area_sqft"]
]

# Target: Total price in lakhs
y = df["Price_Lakhs"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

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

# Train and predict
model.fit(X_train, y_train)
predicted_prices = model.predict(X_test)

# Evaluate model
error = mean_absolute_error(y_test, predicted_prices)

print("Testing records:", len(X_test))
print("Mean Absolute Error:", round(error, 2), "Lakhs")
print("\nActual vs Predicted Prices:")

for actual, predicted in zip(y_test, predicted_prices):
    print(
        f"Actual: ₹{actual:.2f} L | "
        f"Predicted: ₹{predicted:.2f} L"
    )

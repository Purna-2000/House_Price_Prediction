import pandas as pd

# Simple dataset
data = {
    "Area": [1000, 1500, 2000, 1200, 1800],
    "Bedrooms": [2, 3, 4, 2, 3],
    "Bathrooms": [1, 2, 3, 1, 2],
    "Price": [3000000, 5000000, 8000000, 3500000, 6500000]
}

df = pd.DataFrame(data)


from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import joblib

X = df[["Area", "Bedrooms", "Bathrooms"]]
y = df["Price"]

model = LinearRegression()
model.fit(X, y)

# Save model
joblib.dump(model, "house_model.pkl")

print("Model saved successfully!")
import joblib

# Load the trained model
model = joblib.load("customer_churn_model.pkl")

print("Customer Churn Prediction Model Loaded Successfully!")
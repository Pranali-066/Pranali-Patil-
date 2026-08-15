from flask import Flask
import joblib
import os

app = Flask(__name__)

model_path = "notebooks/models/fraud_detection_model.pkl"

if os.path.exists(model_path):
    model = joblib.load(model_path)
    print("✅ Model loaded successfully!")
else:
    print("❌ Model file not found!")

@app.route("/")
def home():
    return "<h2>Fraud Detection Project is Running Successfully!</h2>"

if __name__ == "__main__":
    app.run(debug=True)
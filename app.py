from fastapi import FastAPI
from model import train_model

app = FastAPI()

print("Initializing System...")
model = train_model()
print("API is ready to receive requests at port 8000")

@app.get("/")
def read_root():
    return {"message": "ML Model API is live!"}

@app.get("/predict")
def predict(size: float):
    prediction = model.predict([[size]])
    result = float(prediction[0])
    print(f"Prediction requested for size: {size} -> Result: {result}")
    return {"input_size": size, "predicted_price": result}
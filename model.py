from sklearn.linear_model import LinearRegression
import numpy as np

def train_model():
    print("--- Training Started ---")
    
    # Simple Data: House size vs Price
    X = np.array([[600], [800], [1000], [1200], [1500], [2000]])
    y = np.array([150, 180, 220, 250, 310, 400])
    
    model = LinearRegression()
    model.fit(X, y)
    
    print(f"Model trained successfully on {len(X)} samples.")
    print("--- Training Completed ---")
    
    return model
# This tells Python to run the function when the script is executed
if __name__ == "__main__":
    train_model()
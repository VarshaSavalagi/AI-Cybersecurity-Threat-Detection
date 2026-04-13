from src.preprocess import load_data
from src.train import train
from src.predict import predict
from src.visualize import plot

print("Loading data...")
X, y = load_data()

print("Training model...")
train(X, y)

print("Predicting...")
result = predict(1500, 5, 250)

print("Result:", result)

plot()
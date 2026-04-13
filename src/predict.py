import joblib
import numpy as np

def predict(packet_size, failed_logins, request_frequency):
    model = joblib.load("models/model.pkl")

    data = np.array([[packet_size, failed_logins, request_frequency]])
    pred = model.predict(data)

    return "Threat" if pred[0] == 1 else "Safe"
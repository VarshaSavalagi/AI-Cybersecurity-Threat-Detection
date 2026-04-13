import matplotlib.pyplot as plt
import pandas as pd

def plot():
    df = pd.read_csv("data/cyber.csv")

    plt.scatter(df['packet_size'], df['request_frequency'], c=df['label'])
    plt.xlabel("Packet Size")
    plt.ylabel("Request Frequency")
    plt.title("Cyber Threat Distribution")
    plt.show()
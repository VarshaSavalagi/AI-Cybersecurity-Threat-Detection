# 🔐 AI Cybersecurity Threat Detection System

## 🚀 Project Overview
This project is an AI-powered cybersecurity threat detection system that uses machine learning to identify suspicious network activity. It analyzes patterns such as packet size, failed login attempts, and request frequency to classify whether a system behavior is **Safe** or a **Threat**.

The goal is to simulate a real-world intrusion detection system (IDS) using data-driven intelligence.

---

## ❗ Problem Statement
With the increasing number of cyberattacks, traditional rule-based systems fail to detect evolving threats.

This project addresses:
- Detection of abnormal network behavior
- Early identification of potential cyber threats
- Reduction of manual monitoring efforts

---

## 🌍 Industry Relevance
This project is highly relevant in:
- Cybersecurity & Ethical Hacking
- Network Security Monitoring
- SOC (Security Operations Center) systems
- FinTech, Healthcare, and Enterprise Security

Machine learning-based threat detection is widely used in companies like:
- Cloud service providers
- Banking systems
- Enterprise IT infrastructures

---

## 🛠️ Tech Stack

- **Programming Language:** Python
- **Libraries:**
  - Pandas
  - NumPy
  - Scikit-learn
  - Matplotlib
  - Joblib

---

## 🏗️ Architecture


```
        +-------------------+
        |   Dataset (CSV)   |
        +-------------------+
                  ↓
        +-------------------+
        |   Preprocessing   |
        | (Scaling, Split)  |
        +-------------------+
                  ↓
        +-------------------+
        | Model Training    |
        | Random Forest     |
        +-------------------+
                  ↓
        +-------------------+
        | Prediction Engine |
        +-------------------+
                  ↓
        +-------------------+
        | Visualization     |
        +-------------------+
```

````

---

## 📊 Dataset Details

- File: `data/cyber.csv`
- Features:
  - `packet_size`
  - `failed_logins`
  - `request_frequency`
- Target:
  - `label` (0 = Safe, 1 = Threat)

---

## ⚙️ Installation Steps

1. Clone the repository:
```bash
git clone <your-repo-link>
cd AI-Cybersecurity-Threat-Detection
````

2. Create virtual environment (optional but recommended):

```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run

Run the main script:

```bash
python main.py
```

This will:

* Load dataset
* Train the model
* Make predictions
* Display results
* Show visualization

---

## 📈 Results

* Model Used: Random Forest Classifier
* Accuracy: Printed during execution (depends on dataset split)
* Output Example:

```
Result: Threat
```

---

## 📚 Learning Outcomes

Through this project, you will learn:

* Data preprocessing & feature scaling
* Machine learning model training
* Classification using Random Forest
* Model saving & loading using Joblib
* Data visualization
* Building an end-to-end ML pipeline

---

## 💡 Future Improvements

* Add real-time data streaming
* Deploy using Flask / FastAPI
* Integrate with dashboards
* Use deep learning models
* Improve dataset quality

---
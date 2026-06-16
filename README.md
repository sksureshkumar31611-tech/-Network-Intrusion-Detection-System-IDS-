# 🔐 Network Intrusion Detection System (IDS)

A machine learning–based system that analyzes network traffic data and automatically classifies it as **normal** or **malicious (attack)**, complete with an interactive web dashboard for real-time predictions.

Built as a final year ECE project, combining classical ML techniques with a practical, demo-ready interface.

---

## 📌 Overview

Network intrusion detection is a core problem in cybersecurity — identifying malicious traffic (DoS, port scans, brute force attempts, etc.) before it causes damage. This project uses the benchmark **NSL-KDD dataset** to train and compare multiple machine learning models, then deploys the best-performing model in a **Streamlit dashboard** where users can upload traffic data and get instant attack predictions with confidence scores.

---

## ✨ Features

- Binary classification of network traffic: **Normal vs Attack**
- Trained and benchmarked two models: **Random Forest** and **XGBoost**
- Handles unseen categorical values gracefully (robust to real-world data drift)
- Interactive web dashboard built with Streamlit — upload a file, get instant results
- Visual analytics: confusion matrices, accuracy metrics, attack distribution charts
- Clean, modular project structure (data, models, notebooks separated)

---

## 🛠️ Tech Stack

| Category | Tools |
|---|---|
| Language | Python 3 |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn, XGBoost |
| Visualization | Matplotlib, Seaborn |
| Web Dashboard | Streamlit |
| Model Persistence | Joblib |

---

## 📂 Dataset

This project uses the **[NSL-KDD dataset](https://www.kaggle.com/datasets/hassan06/nslkdd)**, an improved version of the classic KDD'99 dataset that removes redundant records and includes attack types not seen during training — making it a more realistic benchmark for evaluating generalization.

- **Training set:** `KDDTrain+.txt` — 125,973 records
- **Test set:** `KDDTest+.txt` — 22,544 records
- **41 features** per record (duration, protocol type, service, byte counts, error rates, etc.)
- **22 attack types** grouped into a binary label: `Normal` (0) or `Attack` (1)

---

## 📁 Project Structure

```
main-project/
├── data/
│   ├── KDDTrain+.txt
│   └── KDDTest+.txt
├── models/
│   ├── ids_model.pkl          # Trained XGBoost model
│   ├── scaler.pkl             # Fitted StandardScaler
│   └── label_encoders.pkl     # Fitted LabelEncoders for categorical features
├── notebooks/
│   └── 01_EDA.ipynb           # Data loading, preprocessing, training, evaluation
├── app.py                     # Streamlit dashboard
└── README.md
```

---

## ⚙️ Setup & Installation

**1. Clone the repository**
```bash
git clone https://github.com/sksureshkumar31611-tech/-Network-Intrusion-Detection-System-IDS-.git
cd -Network-Intrusion-Detection-System-IDS-
```

**2. Install dependencies**
```bash
pip install pandas numpy matplotlib seaborn scikit-learn xgboost streamlit jupyter
```

**3. Download the dataset**

Download `KDDTrain+.txt` and `KDDTest+.txt` from [Kaggle](https://www.kaggle.com/datasets/hassan06/nslkdd) and place them inside the `data/` folder.

**4. Train the model**

Open and run `notebooks/01_EDA.ipynb` from top to bottom. This will preprocess the data, train both models, evaluate them, and save the best-performing model into `models/`.

**5. Launch the dashboard**
```bash
streamlit run app.py
```

The app opens automatically at `http://localhost:8501`.

---

## 🚀 Usage

1. Open the dashboard in your browser
2. Upload a CSV/TXT file in NSL-KDD format (you can use `KDDTest+.txt` as a sample)
3. View the predictions table, confidence scores, and attack distribution chart
4. If your file includes ground-truth labels, the dashboard also displays live accuracy

---

## 📊 Results

| Model | Accuracy | Attack Recall | Attack Precision |
|---|---|---|---|
| Random Forest | 77.07% | 62% | 97% |
| **XGBoost** | **80.10%** | **67%** | **97%** |

XGBoost was selected as the final model — it detects more attacks than Random Forest (8,631 vs 7,941 true positives) while keeping false alarms equally low.

> **Note on accuracy:** Unlike the older KDD'99 dataset, NSL-KDD's test set deliberately includes attack patterns absent from training data. This means accuracy in the 75–85% range reflects genuine generalization to unseen attacks, rather than memorization — a known and expected characteristic of this benchmark, also seen in published research using this dataset.

### Confusion Matrices

*(Add your `confusion_matrix.png` here once uploaded to the repo)*

```markdown
![Confusion Matrix](confusion_matrix.png)
```

---

## 🔮 Future Improvements

- Multi-class classification (identify specific attack type, not just normal/attack)
- Real-time packet capture integration (e.g., using Scapy or pyshark) instead of static file upload
- Deep learning models (LSTM/CNN-1D) for sequential traffic pattern detection
- Deploy dashboard publicly via Streamlit Community Cloud

---

## 👤 Author

**Sureshkumar B**
Final Year, Electronics & Communication Engineering
📧 sksureshkumar31611@gmail.com

---

## 📄 License

This project is for academic purposes. Feel free to fork and build upon it for your own learning.

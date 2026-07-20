# 🚜 Bulldozer Price Prediction

A Machine Learning web application that predicts the resale price of bulldozers based on machine specifications and sale details.

Built using **Scikit-learn**, **Pandas**, and **Streamlit**.

---

## 📌 Features

- Predict bulldozer resale price instantly
- Streamlit web interface
- Random Forest Regressor model
- Automated preprocessing pipeline
- Dynamic dropdown menus generated from training data
- Model metadata and training score displayed in the sidebar

---

## 🛠️ Tech Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Streamlit

---

## 📂 Project Structure

```
bulldozer-price-prediction/
│
├── app.py
├── predict.py
├── preprocessing.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── model/
│   ├── bulldozer_price_model.pkl
│   ├── feature_names.pkl
│   ├── metadata.pkl
│   └── model_info.pkl
│
├── data/
├── notebooks/
└── screenshots/
```

---

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/bulldozer-price-prediction.git
```

Move into the project

```bash
cd bulldozer-price-prediction
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate it

Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

## 📊 Model

Algorithm:

- Random Forest Regressor

Dataset:

- Blue Book for Bulldozers (Kaggle)

Evaluation Metric:

- RMSLE

---

## 📸 Screenshots

### Home Page

![Home](screenshots/HOME.png)

### Prediction

![Prediction](screenshots/PREDICTION.png)
---

## 📈 Future Improvements

- Add more input features
- Improve UI
- Deploy using Docker
- Add prediction history
- Explain predictions using SHAP

---

## Note

The trained model file and dataset are not included in this repository because they exceed GitHub's file size limits. The repository contains the complete source code, preprocessing pipeline, and application used for the project.

## 👨‍💻 Author

**Avni Patidar**


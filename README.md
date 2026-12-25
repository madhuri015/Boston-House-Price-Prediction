# 🏡 Boston House Price Prediction

A Machine Learning-based web application that estimates house prices using property and neighbourhood characteristics.

## 📌 Project Overview

This project predicts the estimated value of houses using a **Random Forest Regression** model trained on the historical Boston Housing dataset.

The application provides a simple, interactive web interface where users can enter property details and receive an estimated house price.

## Live Demo

Try the application here: [EstateValue – Property Valuation](https://madhuri-house-price-prediction.streamlit.app/)

## ✨ Features

- Data cleaning and preprocessing
- Exploratory Data Analysis (EDA)
- Handling missing values using Simple Imputer
- Feature selection and preparation
- Linear Regression and Random Forest model training
- Model evaluation using regression metrics
- Interactive house price prediction
- Streamlit web application
- Model persistence using Joblib

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib
- Jupyter Notebook

## 🤖 Machine Learning Models

Two regression algorithms were implemented and evaluated:

1. Linear Regression
2. Random Forest Regressor

**Best-performing model:** Random Forest Regressor

### Model Evaluation

| Metric | Linear Regression | Random Forest |
|---|---:|---:|
| MAE | 3.0797 | 2.0307 |
| MSE | 23.6717 | 8.0548 |
| RMSE | 4.8654 | 2.8381 |
| R² Score | 0.6772 | 0.8902 |

Random Forest achieved better performance on the test dataset.

## 📊 Dataset

The project uses the historical Boston Housing dataset.

- Total records: 506
- Original columns: 14
- Input features used: 12
- Target variable: MEDV

The `B` feature was excluded from model training.

## 📂 Project Structure

```text
Boston-House-Price-Prediction/
│
├── app.py
├── Boston_House_Price_Prediction.ipynb
├── HousingData.csv
├── house_price_model.pkl
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd Boston-House-Price-Prediction
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## ⚠️ Disclaimer

This project uses the historical Boston Housing dataset for educational and demonstration purposes only.

The dataset has known ethical limitations and does not represent current real-estate market conditions. Predictions should not be treated as actual property valuations or financial advice.

## 👩‍💻 Author

**Madhuri**

B.Tech – Computer Science and Engineering (AI & ML)


# Loan Default Prediction API

An end-to-end Machine Learning project that predicts whether a customer is likely to default on a loan based on financial and personal information.

The project covers the complete Machine Learning workflow, including data analysis, preprocessing, feature engineering, model training, evaluation, deployment with FastAPI, database integration using PostgreSQL, and containerization with Docker.

---

# Project Overview

This project predicts loan default using supervised machine learning.

The workflow includes:

- Exploratory Data Analysis (EDA)
- Data preprocessing
- Feature engineering
- Handling categorical and numerical features
- Model training
- Model comparison
- Feature importance analysis
- Model persistence with Joblib
- REST API using FastAPI
- PostgreSQL database integration
- Docker containerization

---

# Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- XGBoost
- Joblib
- FastAPI
- PostgreSQL
- Psycopg2
- Docker
- Docker Compose

---

# Project Structure

```
loan-default-prediction/
│
├── api/
│   ├── main.py              # FastAPI application
│   ├── model.py             # Load model and make predictions
│   ├── schemas.py           # Request validation
│   ├── crud.py              # Database operations
│   └── database.py          # PostgreSQL connection
│
├── data/
│
├── models/
│   ├── loan_default_model.pkl
│   └── preprocessor.pkl
│
├── notebooks/
│   ├── 01_eda.ipynb
│   ├── 02_preprocessing.ipynb
│   └── 03_model_training.ipynb
│
├── sql/
│   └── create_predictions_table.sql
│
├── Dockerfile
├── docker-compose.yml
├── README.md
├── .gitignore
└── .env.example
```

---

# Machine Learning Workflow

## 1. Exploratory Data Analysis

Performed:

- Dataset inspection
- Missing value analysis
- Duplicate detection
- Target distribution
- Feature distributions
- Correlation analysis
- Numerical feature visualization
- Categorical feature visualization

---

## 2. Data Preprocessing

Implemented:

- Train/Test split
- One-Hot Encoding
- Numerical feature scaling
- ColumnTransformer pipeline
- Scikit-learn Pipeline

---

## 3. Model Training

Three classification models were trained:

- Logistic Regression
- Random Forest Classifier
- XGBoost Classifier

---

## 4. Model Evaluation

Models were evaluated using:

- Accuracy
- Precision
- Recall
- F1 Score
- ROC-AUC Score

A comparison table was generated to select the best-performing model.

---

## 5. Feature Importance

The most important features were extracted and visualized using the trained Random Forest model.

---

## 6. Model Persistence

The trained model and preprocessing pipeline were saved using Joblib:

```
loan_default_model.pkl
preprocessor.pkl
```

---

# REST API

The project exposes a REST API using FastAPI.

## Available Endpoints

### GET /

Returns a welcome message.

---

### GET /health

Returns the application health status.

Example:

```json
{
    "status": "healthy"
}
```

---

### POST /predict

Predicts whether a customer is likely to default.

Example Request

```json
{
    "Age": 35,
    "Income": 70000,
    "LoanAmount": 15000,
    "CreditScore": 720,
    "MonthsEmployed": 48,
    "NumCreditLines": 4,
    "InterestRate": 8.5,
    "LoanTerm": 36,
    "DTIRatio": 0.25,
    "Education": "Bachelor",
    "EmploymentType": "Full-time",
    "MaritalStatus": "Single",
    "HasMortgage": "No",
    "HasDependents": "No",
    "LoanPurpose": "Home",
    "HasCoSigner": "Yes"
}
```

Example Response

```json
{
    "prediction": 0,
    "default_probability": 0.0983
}
```

---

# Database Integration

Every prediction is automatically stored inside PostgreSQL.

Stored information includes:

- Customer input features
- Model prediction
- Default probability
- Timestamp

---

# Docker

The application is fully containerized.

Services:

- FastAPI
- PostgreSQL

--- 

# Important NOTES

## Dataset

The raw and processed datasets are not included in this repository because of their file sizes.

To reproduce the project:

1. Download the raw dataset from the following link: https://www.kaggle.com/datasets/nikhil1e9/loan-default
2. Place it inside:

   `data/raw/Loan_data.csv`

3. Run the notebooks in this order:

   - `01_eda.ipynb`
   - `02_preprocessing.ipynb`
   - `03_model_training.ipynb`

The processed dataset will be created.

## Trained Model

The trained model is not committed to the repository because it is approximately
84 MB.

It can be recreated by running:

`notebooks/03_model_training.ipynb`

The generated file should be saved as:

`models/loan_default_model.pkl`




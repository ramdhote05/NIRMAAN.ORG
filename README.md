# 📞 Telecom Customer Churn Predictor

An end-to-end Machine Learning web application designed to predict customer churn for a telecommunications company. This project analyzes customer demographic data, account details, and subscribed services to identify customers at risk of leaving, allowing businesses to take proactive retention measures.

---

## 📌 Project Overview

Customer churn is a critical metric for subscription-based businesses. Retaining existing customers is often far more cost-effective than acquiring new ones. This repository contains:
- Exploratory Data Analysis (EDA) and Model Training workflow in a Jupyter Notebook.
- A trained Machine Learning model serialized as a `.pkl` file.
- A Flask/Streamlit web app (`app.py`) providing a user interface to input customer parameters and receive real-time churn predictions.

---

## 📂 Repository Structure

```text
├── Customer_Churn_Prediction.ipynb    # Jupyter Notebook for EDA, preprocessing, and model training
├── WA_Fn-UseC_-Telco-Customer-Churn.csv # Telco Customer Churn dataset
├── app.py                              # Web application for serving predictions
├── churn_model.pkl                     # Serialized trained Machine Learning model
├── requirements.txt                    # Project dependencies
└── README.md                           # Project documentation

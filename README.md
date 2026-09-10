# Retail Demand Forecasting

A retail demand forecasting project designed to predict future sales for store-item combinations and support inventory planning decisions. The project combines time-series feature engineering, model comparison, and a deployed Streamlit interface to turn demand prediction into a practical business decision-support tool.

The workflow is implemented in two main parts:

1. `fyr.ipynb` for exploratory analysis, feature engineering, model training, evaluation, and pipeline serialization.
2. `streamlit_app.py` for interactive forecasting and business recommendations.

Live app: <https://retaildemandforcast-8n93ffusdy4aqxthebxsta.streamlit.app/>

## Project Objective

Retailers often struggle to balance stock availability with inventory cost. This project addresses that challenge by forecasting future demand based on historical sales behavior, pricing, promotions, and temporal patterns.

The model predicts sales for a selected store and item, then translates the forecast into a simple business recommendation such as:

- High demand: increase inventory and prepare replenishment
- Moderate demand: maintain stock and monitor promotion impact
- Low demand: avoid overstocking and consider pricing adjustments

This makes the project useful not only as a machine learning exercise, but also as a decision-support tool for operations and merchandising teams.

## Business Value

- Helps reduce stockouts and excess inventory
- Supports better inventory planning decisions
- Uses historical demand patterns to estimate future needs
- Provides a practical sales forecasting workflow that can be extended to production use

## Dataset

The project uses `retail_sales.csv`, which contains one row per store, item, and date. The dataset includes:

| Column | Description |
| --- | --- |
| `date` | Sales date used to derive calendar features |
| `store_id` | Store identifier |
| `item_id` | Item identifier |
| `sales` | Target variable: units sold |
| `price` | Product price |
| `promo` | Promotion flag |
| `weekday` | Day of the week |
| `month` | Month value |

## Feature Engineering

The model uses a combination of business, temporal, and historical demand features:

### Business features
- `store_id`
- `item_id`
- `price`
- `promo`

### Calendar features
- `weekday`
- `month_num`
- `year`
- `day`
- `weekofyear`
- `is_weekend`
- `month_sin`
- `month_cos`

### Historical demand features
- `lag_1`
- `lag_7`
- `lag_14`
- `lag_30`
- `rolling_mean_7`
- `rolling_mean_14`
- `rolling_mean_30`
- `rolling_std_14`

These features help capture both seasonal effects and short-term sales momentum, which are important in retail forecasting.

## Modeling Workflow

The notebook follows a complete machine learning pipeline:

1. Load and preprocess the sales dataset
2. Convert dates and sort chronologically
3. Engineer lag, rolling, and calendar features
4. Remove rows with incomplete historical data
5. Split the dataset chronologically into training and testing sets
6. Train and compare multiple models:
   - XGBoost Regressor
   - Random Forest Regressor
   - Ridge Regression
7. Evaluate with time-series cross-validation and standard regression metrics
8. Save the best-performing pipeline for deployment
9. Deploy the trained model through Streamlit

## Model Evaluation

The notebook compares multiple forecasting approaches and uses time-series validation to evaluate predictive performance. The project emphasizes:

- MAE (Mean Absolute Error)
- RMSE (Root Mean Squared Error)
- R-squared
- Time-aware validation strategies for sequential data

The final model is packaged with preprocessing steps so the app applies the same transformations used during training.

## Repository Structure

| File | Purpose |
| --- | --- |
| `retail_sales.csv` | Retail sales dataset used for training and validation |
| `fyr.ipynb` | Notebook for preprocessing, feature engineering, modeling, and evaluation |
| `streamlit_app.py` | Interactive app for demand forecasting |
| `requirements.txt` | Package dependencies for the project |
| `demand_pipeline.pkl` | Saved trained pipeline generated from the notebook |
| `demand_model.pkl` | Backup model artifact used by the app |
| `demand_pipeline_fallback.pkl` | Ridge fallback created when XGBoost loading fails |

## Tech Stack

- Python
- pandas
- NumPy
- scikit-learn
- XGBoost
- Streamlit
- joblib
- Jupyter Notebook

## Installation

Python 3.9 or newer is recommended.

### Create a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Optional packages for notebook training

```powershell
python -m pip install xgboost jupyter matplotlib
```

## Train the Model

```powershell
jupyter notebook fyr.ipynb
```

Run all notebook cells in order. This creates the model pipeline file used by the app.

## Run the Streamlit App

```powershell
streamlit run streamlit_app.py --server.port 8503
```

Then open the local URL shown by Streamlit, typically:

`http://localhost:8503`

## App Features

The Streamlit app allows the user to provide:

- store ID
- item ID
- item price
- promotion status
- prediction date
- recent historical sales values

It then:

- derives calendar features
- builds the required feature set
- loads the saved pipeline
- predicts future sales
- displays the final demand estimate and a business recommendation

## Project Impact

This project demonstrates practical machine learning in a business context by connecting predictive analytics to inventory decisions. It is suitable as a portfolio project for roles involving:

- Data Science
- Machine Learning
- Retail Analytics
- Business Intelligence
- Forecasting and Operations Analytics

## Limitations and Future Improvements

- Historical features are currently entered manually rather than generated automatically from store-item history
- Forecast is a point estimate and does not include confidence intervals
- Model monitoring and drift detection are not yet implemented
- Inventory thresholds are rule-based and can be refined with business constraints such as lead time and service level
- A more advanced version could include automated retraining, dashboards, and API deployment

## Reproducibility

The project uses deterministic feature definitions and fixed random states for model training. Results may still vary across different library versions, environments, and data changes, so it is important to keep the dataset, environment, dependency versions, and model artifacts together when reproducing results.

## License

This project is for educational and portfolio use.

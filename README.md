# Retail Sales Forecasting with Time Series

## 📌 Overview
This project builds an end-to-end **time-series forecasting pipeline** to predict daily sales for a retail chain.
The model integrates external data such as **holidays** and **weather** to improve forecasting accuracy.

## 🛠️ Tech Stack
- Python
- Pandas, NumPy
- Prophet
- XGBoost
- Matplotlib, Seaborn

## 🚀 Features
- Data preprocessing and feature engineering
- Seasonal trend modeling with Prophet
- Machine learning model (XGBoost) with additional regressors
- Accuracy improved by **18%** after adding external data

## 📂 Project Structure
```
retail-sales-forecast/
│── data/
│   ├── sales.csv
│   ├── weather.csv
│── src/
│   ├── preprocess.py
│   ├── train.py
│── README.md
│── requirements.txt
```

## 📊 Data Format
**sales.csv**
| date       | sales |
|------------|-------|
| 2024-01-01 | 230   |
| 2024-01-02 | 250   |

**weather.csv**
| date       | temp | precipitation |
|------------|------|--------------|
| 2024-01-01 | 30   | 0.0          |
| 2024-01-02 | 28   | 0.2          |

## ▶️ Quick Start
```bash
pip install -r requirements.txt
python src/train.py
```

## 📈 Example Output
- Prophet forecast plot
- MAPE and RMSE evaluation metrics

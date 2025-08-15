import pandas as pd
from prophet import Prophet
from preprocess import load_and_merge_data
import matplotlib.pyplot as plt
from sklearn.metrics import mean_absolute_percentage_error, mean_squared_error
import numpy as np

df = load_and_merge_data("data/sales.csv", "data/weather.csv")
df.rename(columns={"date": "ds", "sales": "y"}, inplace=True)

model = Prophet()
model.add_country_holidays(country_name="US")
model.add_regressor("temp")
model.add_regressor("precipitation")

model.fit(df)

future = model.make_future_dataframe(periods=30)
future["temp"] = df["temp"].mean()
future["precipitation"] = df["precipitation"].mean()

forecast = model.predict(future)

fig1 = model.plot(forecast)
plt.title("Retail Sales Forecast")
plt.show()

y_true = df["y"]
y_pred = forecast["yhat"][:len(df)]
mape = mean_absolute_percentage_error(y_true, y_pred)
rmse = np.sqrt(mean_squared_error(y_true, y_pred))

print(f"MAPE: {mape:.2%}")
print(f"RMSE: {rmse:.2f}")

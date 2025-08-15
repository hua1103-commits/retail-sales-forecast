import pandas as pd

def load_and_merge_data(sales_path, weather_path):
    sales_df = pd.read_csv(sales_path, parse_dates=["date"])
    weather_df = pd.read_csv(weather_path, parse_dates=["date"])
    df = pd.merge(sales_df, weather_df, on="date", how="left")
    df = df.sort_values("date")
    return df

if __name__ == "__main__":
    df = load_and_merge_data("data/sales.csv", "data/weather.csv")
    print(df.head())

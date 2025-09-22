from prophet import Prophet
import pandas as pd
import random

def predict_soil_moisture(history_df):
    model = Prophet()
    model.fit(history_df)
    future = model.make_future_dataframe(periods=7)
    forecast = model.predict(future)
    return forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].tail(7)

def generate_recommendations(forecast_df):
    recs = []
    for _, row in forecast_df.iterrows():
        if row['yhat'] < 30:
            recs.append(f"Soil moisture predicted below 30% on {row['ds'].date()} - Recommend irrigation")
    if not recs:
        recs.append("No urgent irrigation needed in next week")
    return recs

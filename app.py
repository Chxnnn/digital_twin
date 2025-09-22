from flask import Flask, render_template, request, jsonify
from data_ingest import get_weather
from crop_model import twin
from predictor import predict_soil_moisture, generate_recommendations
from preprocessing import clean_and_extract
import pandas as pd
import datetime
import json
import random

app = Flask(__name__)

# Simulated historical data for Prophet
history_df = pd.DataFrame({
    'ds': pd.date_range(datetime.date.today() - pd.Timedelta(days=30), periods=30),
    'y': [random.uniform(25, 65) for _ in range(30)]
})

def weather_recommendation(weather):
    rain = weather.get('rainfall', 0)
    humidity = weather.get('humidity', 0)
    temperature = weather.get('temperature', 0)
    if rain > 2:
        return "Rain expected - good for irrigation"
    elif humidity < 30:
        return "Low humidity - avoid overwatering"
    elif temperature > 30:
        return "Hot day - monitor soil moisture closely"
    else:
        return "Weather stable for crop growth"

@app.route('/')
def index():
    weather_raw = get_weather()
    weather = clean_and_extract(weather_raw)
    twin.update(weather)
    forecast_df = predict_soil_moisture(history_df)
    recommendations = generate_recommendations(forecast_df)
    ndvi_json = json.dumps(weather['ndvi_grid'])
    recommendation_text = weather_recommendation(weather)
    

    return render_template('dashboard.html',
        crop=twin,
        weather=weather,
        forecast=forecast_df.to_dict(orient='records'),
        recommendations_text = weather_recommendation(weather),
        ndvi_json=ndvi_json
    )

@app.route('/control', methods=['POST'])
def control():
    action = request.json.get('action')
    twin.process_action(action)
    return jsonify({
        "stage": twin.stage,
        "height": twin.height,
        "health": twin.health
    })

if __name__ == "__main__":
    app.run(debug=True)

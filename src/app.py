

from flask import Flask, jsonify
import os
import requests

from src.climate import load_co2_data
from src.s3_storage import read_climate_data_from_s3

app = Flask(__name__)

API_KEY = os.environ.get("WEATHER_API_KEY")


@app.route("/")
def home():
    return jsonify({
        "project": "GreenTech Analytics",
        "purpose": "Sustainable Cloud Data Processing",
        "cloud_model": "NIST Cloud Computing Model",
        "status": "Prototype Running"
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": "GreenTech Analytics"
    })


@app.route("/climate/co2")
def climate_co2():
    df = load_co2_data()

    return jsonify({
        "project": "GreenTech Analytics",
        "dataset": "Historical CO2 Data",
        "unit": "ppm",
        "records": len(df),
        "data": df.head(10).to_dict(orient="records")
    })


@app.route("/climate/temperature")
def climate_temperature():

    import pandas as pd

    file_path = os.path.join(
        os.path.dirname(__file__),
        "..",
        "data",
        "climate_data.csv"
    )

    df = pd.read_csv(file_path)
    df = df[df["indicator"] == "temp"]

    return jsonify({
        "project": "GreenTech Analytics",
        "dataset": "Historical Global Temperature Data",
        "unit": "Celsius",
        "records": len(df),
        "data": df.head(10).to_dict(orient="records")
    })

@app.route("/climate/combined")
def climate_combined():

    from src.climate import get_climate_data, get_climate_statistics
    df = get_climate_data()

    return jsonify({
        "project": "GreenTech Analytics",
        "dataset": "Combined CO2 and Temperature Data",
        "records": len(df),
        "statistics": get_climate_statistics(),
        "data": df.head(10).to_dict(orient="records")
    })

@app.route("/weather/<city>")
def weather(city):

    if not API_KEY:
        return jsonify({
            "error": "Weather API key not configured"
        }), 500

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(url, params=params, timeout=10)

    if response.status_code != 200:
        return jsonify({
            "error": "Unable to fetch weather data",
            "details": response.json()
        }), response.status_code

    data = response.json()

    return jsonify({
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "weather": data["weather"][0]["description"],
        "source": "OpenWeatherMap"
    })


@app.route("/climate/s3")
def climate_s3():

    df = read_climate_data_from_s3()

    return jsonify({
        "project": "GreenTech Analytics",
        "dataset": "Climate Data from AWS S3",
        "storage": "Amazon S3",
        "records": len(df),
        "data": df.head(10).to_dict(orient="records")
    })
    
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000))
    )

from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

# ====================================
# OPENWEATHERMAP API KEY
# ====================================
# After creating your API key from:
# https://openweathermap.org/api
# PASTE it below 👇
API_KEY = "6b94ac55eec8ad041e46275a43c5aa5c"


# ====================================
# ROUTES FOR PAGES
# ====================================

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/predict")
def predict():
    return render_template("predict.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")


# ====================================
# WEATHER API ENDPOINT
# ====================================

@app.route("/get_weather", methods=["POST"])
def get_weather():
    city = request.json.get("city")

    if not city:
        return jsonify({"error": "City name is required"})

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(url)
    data = response.json()

    if data.get("cod") != 200:
        return jsonify({"error": "City not found"})

    weather_data = {
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "wind": data["wind"]["speed"],
        "condition": data["weather"][0]["main"],
        "description": data["weather"][0]["description"]
    }

    return jsonify(weather_data)


# ====================================
# RUN SERVER
# ====================================
if __name__ == "__main__":
    app.run(debug=True)

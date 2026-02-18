#!/usr/bin/env python3
from flask import Flask, request, jsonify
from anki_vector import Robot
from anki_vector.util import degrees

# -----------------------------
# Weather mapping
# -----------------------------
weather_map = {
    "Tornado": "Windy",
    "Tropical Storm": "Rain",
    "Hurricane": "Windy",
    "Strong Storms": "Rain",
    "Thunder and Hail": "Thunderstorms",
    "Rain to Snow Showers": "Rain",
    "Rain / Sleet": "Rain",
    "Wintry Mix Snow / Sleet": "Snow",
    "Freezing Drizzle": "Rain",
    "Drizzle": "Rain",
    "Freezing Rain": "Rain",
    "Light Rain": "Rain",
    "Rain": "Rain",
    "Scattered Flurries": "Snow",
    "Light Snow": "Snow",
    "Blowing / Drifting Snow": "Snow",
    "Snow": "Snow",
    "Hail": "Rain",
    "Sleet": "Rain",
    "Blowing Dust / Sandstorm": "Windy",
    "Foggy": "Cloudy",
    "Haze / Windy": "Windy",
    "Smoke / Windy": "Windy",
    "Breezy": "Windy",
    "Blowing Spray / Windy": "Windy",
    "Frigid / Ice Crystals": "Sunny",
    "Cloudy": "Cloudy",
    "Mostly Cloudy": "Cloudy",
    "Mist": "Cloudy",
    "Partly Cloudy": "Cloudy",
    "Clear": "Stars",
    "Sunny": "Sunny",
    "Fair / Mostly Clear": "Sunny",
    "Fair / Mostly Sunny": "Sunny",
    "Mixed Rain & Hail": "Rain",
    "Hot": "Sunny",
    "Isolated Thunderstorms": "Thunderstorms",
    "Thunderstorms": "Thunderstorms",
    "Heavy Rain": "Rain",
    "Heavy Snow": "Snow",
    "Blizzard": "Snow",
    "Not Available (N/A)": "Count",
    "Scattered Showers": "Rain",
    "Scattered Snow Showers": "Snow",
    "Scattered Thunderstorms": "Thunderstorms",
    "Patchy light rain with thunder": "Thunderstorms",
    "Moderate or heavy rain with thunder": "Thunderstorms",
    "Patchy light snow with thunder": "Thunderstorms",
    "Moderate or heavy snow with thunder": "Thunderstorms",
    "Moderate or heavy showers of ice pellets": "Rain",
    "Light showers of ice pellets": "Rain",
    "Light snow showers": "Snow",
    "Moderate or heavy snow showers": "Snow",
    "Light sleet showers": "Rain",
    "Torrential rain shower": "Rain",
    "Moderate or heavy rain shower": "Rain",
    "Light rain shower": "Rain",
    "Ice pellets": "Rain",
    "Heavy snow": "Snow",
    "Patchy heavy snow": "Snow",
    "Moderate snow": "Snow",
    "Patchy moderate snow": "Snow",
    "Patchy light snow": "Snow",
    "Moderate or heavy sleet": "Rain",
    "Light sleet": "Rain",
    "Moderate or heavy freezing rain": "Rain",
    "Light freezing rain": "Rain",
    "Heavy rain": "Rain",
    "Heavy rain at times": "Rain",
    "Moderate rain": "Rain",
    "Moderate rain at times": "Rain",
    "Light rain": "Rain",
    "Patchy light rain": "Rain",
    "Heavy freezing drizzle": "Rain",
    "Light drizzle": "Rain",
    "Patchy light drizzle": "Rain",
    "Freezing fog": "Cloudy",
    "Fog": "Cloudy",
    "Blowing snow": "Snow",
    "Thundery outbreaks possible": "Thunderstorms",
    "Patchy freezing drizzle possible": "Rain",
    "Patchy sleet possible": "Rain",
    "Patchy rain possible": "Rain",
    "Patchy snow possible": "Snow",
    "Overcast": "Cloudy",
    "Partly cloudy": "Cloudy"
}

# -----------------------------
# Flask App
# -----------------------------
app = Flask(__name__)

def vector_react_to_weather(robot, condition):
    category = weather_map.get(condition, "Count")  # fallback
    if category == "Rain":
        robot.behavior.say_text("Better grab an umbrella!")
        robot.anim.play_animation_trigger("LookDown")
    elif category == "Snow":
        robot.behavior.say_text("It's snowy outside!")
        robot.anim.play_animation_trigger("Celebrate")
    elif category == "Windy":
        robot.behavior.say_text("Hold on tight, it's windy!")
        robot.anim.play_animation_trigger("Greet")
    elif category == "Thunderstorms":
        robot.behavior.say_text("Thunderstorm warning!")
        robot.anim.play_animation_trigger("LookAround")
    elif category == "Sunny":
        robot.behavior.say_text("Lovely sunny day!")
        robot.anim.play_animation_trigger("Greet")
    elif category == "Cloudy":
        robot.behavior.say_text("A bit cloudy today.")
        robot.anim.play_animation_trigger("LookAround")
    elif category == "Stars":
        robot.behavior.say_text("Clear skies tonight.")
        robot.anim.play_animation_trigger("Greet")
    else:
        robot.behavior.say_text("Weather is unclear.")
        robot.anim.play_animation_trigger("LookAround")

# Endpoint to trigger weather reaction
@app.route('/weather', methods=['POST'])
def weather():
    data = request.get_json()
    condition = data.get("condition")
    if not condition:
        return jsonify({"status": "error", "message": "Missing condition"}), 400
    try:
        with Robot() as robot:
            vector_react_to_weather(robot, condition)
        return jsonify({"status": "ok", "condition": condition})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

# Basic status endpoint
@app.route('/status', methods=['GET'])
def status():
    return jsonify({"hostname": "wasuprod", "status": "ready"})

# -----------------------------
# Run server
# -----------------------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

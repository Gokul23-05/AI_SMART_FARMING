from flask import Flask, render_template, jsonify
import random
import os

app = Flask(__name__, 
            template_folder=os.path.join(os.path.dirname(__file__), 'templates'),
            static_folder=os.path.join(os.path.dirname(__file__), 'static'))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ai-data")
def ai_data():
    # Simulated sensor data
    moisture = random.randint(20, 90)
    temperature = random.randint(20, 35)

    # AI logic
    weather = "Cloudy" if moisture > 60 else "Sunny"
    rain = "High" if moisture > 70 else "Low"

    irrigation = "ON" if moisture < 40 else "OFF"

    crop_health = "Healthy" if moisture > 40 and temperature < 35 else "At Risk"

    return jsonify({
        "moisture": moisture,
        "temperature": temperature,
        "weather": weather,
        "rain": rain,
        "irrigation": irrigation,
        "crop": crop_health
    })

if __name__ == "__main__":
    app.run(debug=True)

from flask import Flask, render_template, request
from gemini_predicator import generate_crop_plan
from dotenv import load_dotenv
import os

# Load API key from .env
load_dotenv()

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get form inputs
        crop = request.form['crop']
        soil = request.form['soil']
        location = request.form['location']
        water = request.form['water']
        duration = int(request.form['duration'])  # Cast to integer
        land_area = float(request.form['land'])   # Cast to float for acres

        # Generate crop plan
        result = generate_crop_plan(crop, soil, location, water, duration, land_area)

        return render_template('result.html', output=result)

    except Exception as e:
        print("❌ Error in /predict route:", e)
        return render_template('result.html', output="An internal error occurred while generating the crop plan.")

if __name__ == '__main__':
    app.run(debug=True)

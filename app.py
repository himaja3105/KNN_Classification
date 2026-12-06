
'''
In this file, we are going to write the backend code
to load the model and predict wine quality.
'''

import pickle
import flask
from flask import Flask, render_template, request
import numpy as np
import sklearn

# Load the trained KNN model
with open("KNN_Model.pkl", "rb") as f:
    model = pickle.load(f)


# Create Flask application
app = Flask(__name__)


# Home page - GET method
@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")


# Prediction page - GET and POST methods
@app.route("/predict", methods=["GET", "POST"])
def predict():

    if request.method == "POST":

        # Collect input values from HTML form
        value = [float(i) for i in request.form.values()]

        # Convert input into a 2D array
        input_data = np.array(value).reshape(1, -1)

        # Predict wine quality
        result = model.predict(input_data)[0]

        # Display prediction result
        return render_template(
            "index.html",
            prediction_text=f"Predicted Wine Quality: {result}"
        )

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)

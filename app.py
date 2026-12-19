import pickle
from flask import Flask, render_template, request

app = Flask(__name__)

# Load the trained model once, when the app starts
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    math = float(request.form["math"])
    reading = float(request.form["reading"])
    writing = float(request.form["writing"])
    group = model.predict([[math, reading, writing]])[0]
    return render_template("index.html",
        prediction=f"Predicted race/ethnicity: {group}")

if __name__ == "__main__":
    app.run(debug=True)
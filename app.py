from flask import Flask, render_template, request, jsonify
import numpy as np, pickle

app = Flask(__name__)
model = pickle.load(open("model.pkl","rb"))

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/home")
def home():
    return render_template("home.html")

@app.route("/predict", methods=["POST"])
def predict():
  try:
    data = request.get_json(force=True)
    feats = [
      float(data["age"]),
      float(data["sex"]),
      float(data["bmi"]),
      float(data["bp"]),
      float(data["tc"]),
      float(data["ldl"]),
      float(data["hdl"]),
      float(data["tch"]),
      float(data["ltg"]),
      float(data["glu"]),
    ]
    X = np.array(feats, dtype=float).reshape(1, -1)
    pred = float(model.predict(X)[0])
    return jsonify(ok=True, prediction=round(pred, 2))
  except Exception as e:
    return jsonify(ok=False, error=str(e)), 400

if __name__ == "__main__":
    app.run(debug=True)

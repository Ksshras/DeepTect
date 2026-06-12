from flask import Flask
from flask import render_template
from flask import request
from flask import jsonify

import os

from utils.predictor import predict_voice

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():

    audio = request.files["audio"]

    path = os.path.join(
        UPLOAD_FOLDER,
        audio.filename
    )

    audio.save(path)

    result = predict_voice(path)

    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
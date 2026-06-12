from flask import Flask, render_template, request, jsonify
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

    if "audio" not in request.files:
        return jsonify({
            "error": "No audio file uploaded"
        })

    audio = request.files["audio"]

    if audio.filename == "":
        return jsonify({
            "error": "No file selected"
        })

    filepath = os.path.join(
        UPLOAD_FOLDER,
        audio.filename
    )

    audio.save(filepath)

    result = predict_voice(filepath)

    return jsonify(result)


if __name__ == "__main__":
    app.run(
        debug=True
    )
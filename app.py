from flask import Flask, render_template, request, jsonify
import os
from gtts import gTTS
from model import predict_disease

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        file = request.files["file"]

        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)

        disease, confidence, problem, solution = predict_disease(filepath)

        # Tamil voice
        text = f"நோய் {disease}. பிரச்சனை {problem}. தீர்வு {solution}"
        audio_path = "static/output.mp3"
        tts = gTTS(text=text, lang="ta")
        tts.save(audio_path)

        videos = {
            "Leaf Spot": "https://www.youtube.com/embed/9sJ8kz2nF0Q",
            "Rust": "https://www.youtube.com/embed/d7h9KX6QZ7Y",
            "Powdery Mildew": "https://www.youtube.com/embed/o7s9kXl1c5Y",
            "Healthy": "https://www.youtube.com/embed/3kZ5gYz9J5U"
        }

        return jsonify({
            "disease": disease,
            "confidence": confidence,
            "problem": problem,
            "solution": solution,
            "audio": "/" + audio_path,
            "video": videos.get(disease, "")
        })

    except Exception as e:
        print("ERROR:", e)
        return jsonify({"error": "Prediction failed"})


if __name__ == "__main__":
    app.run(debug=True)
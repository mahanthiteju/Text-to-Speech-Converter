from flask import Flask, request, render_template_string
from gtts import gTTS
import pyttsx3
import os
import uuid

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Text-to-Speech Converter 🎤</title>
    <style>
        body {
            background: linear-gradient(135deg, #74ABE2, #5563DE);
            font-family: 'Segoe UI', sans-serif;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            color: #333;
            margin: 0;
        }
        .container {
            background: white;
            border-radius: 15px;
            padding: 30px 40px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.2);
            width: 500px;
            text-align: center;
        }
        h2 {
            color: #2b2e4a;
            margin-bottom: 10px;
        }
        textarea {
            width: 100%;
            height: 120px;
            border-radius: 10px;
            border: 2px solid #d1d1d1;
            padding: 10px;
            font-size: 16px;
            margin-top: 10px;
            resize: none;
        }
        select, button {
            width: 80%;
            padding: 10px;
            border-radius: 8px;
            border: none;
            font-size: 16px;
            margin-top: 10px;
        }
        select {
            background: #f1f1f1;
        }
        button {
            background: linear-gradient(90deg, #5563DE, #74ABE2);
            color: white;
            font-weight: bold;
            cursor: pointer;
            transition: all 0.3s ease;
        }
        button:hover {
            transform: scale(1.05);
            box-shadow: 0 4px 15px rgba(85,99,222,0.4);
        }
        audio {
            margin-top: 20px;
        }
        footer {
            margin-top: 15px;
            font-size: 13px;
            color: #666;
        }
    </style>
</head>
<body>
    <div class="container">
        <h2>🎙️ Text-to-Speech Converter</h2>
        <form method="POST" action="/convert">
            <textarea name="text" placeholder="Enter your text here..."></textarea><br>
            <label>🌍 Language:</label><br>
            <select name="lang">
                <option value="en">English</option>
            </select><br>
            <label>⚙️ Engine:</label><br>
            <select name="engine">
                <option value="gtts">Google TTS (Online)</option>
                <option value="pyttsx3">Offline (pyttsx3)</option>
            </select><br>
            <button type="submit">🎧 Convert to Speech</button>
        </form>

        {% if audio_file %}
            <h3>✅ Speech Generated Successfully!</h3>
            <audio controls>
                <source src="{{ audio_file }}" type="audio/mp3">
            </audio>
        {% endif %}

        <footer>Created by Mahanthi Teja ✨</footer>
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET"])
def index():
    return render_template_string(HTML_PAGE)

@app.route("/convert", methods=["POST"])
def convert_text():
    text = request.form.get("text", "").strip()
    lang = request.form.get("lang", "en")
    engine_choice = request.form.get("engine", "gtts")

    if not text:
        return render_template_string(HTML_PAGE, audio_file=None)

    os.makedirs("static", exist_ok=True)
    filename = f"static/{uuid.uuid4().hex[:8]}.mp3"

    if engine_choice == "pyttsx3":
        engine = pyttsx3.init()
        engine.setProperty("rate", 160)
        engine.setProperty("volume", 1.0)
        engine.save_to_file(text, filename)
        engine.runAndWait()
    else:
        tts = gTTS(text=text, lang=lang)
        tts.save(filename)

    return render_template_string(HTML_PAGE, audio_file=filename)

if __name__ == "__main__":
    app.run(debug=True, port=5000)

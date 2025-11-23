from flask import Flask, render_template, requste
from transformers import pipeline

app = Flask(__name__)

sentiment_analyzer = pipeline(
    "sentiment-analysis",
    model="blanchefort/rubert-base-cased-sentiment"
)

@app.route("/", methods=["GET, "POST"])
def index():
    recommendation = ""
    user_text = ""

    if requste.method == "POST":
        user_text = requste.form["message"]

        result = sentiment_analyzer(user_text)[0]
        tabel = result["label"]

        if label == "POSITIVE":
            recommendation = "У тебя отличное настроение!"
        elif label == "NEGATIVE"
            recommendation = "Ты немного грустишь :( "
        else:
            recommendation = "Нейтральное настроение :*"

    return  render_template("index.html", recommendation=recommendation, user_text=user_text)
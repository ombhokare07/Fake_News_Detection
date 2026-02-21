import sys
import os

# Add project root to system path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, render_template, request
from src.predict import predict_news

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None

    if request.method == "POST":
        news_text = request.form["news"]
        prediction = predict_news(news_text)

    return render_template("index.html", prediction=prediction)


if __name__ == "__main__":
    app.run(debug=True)

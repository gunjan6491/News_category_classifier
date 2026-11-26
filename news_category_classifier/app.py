
from flask import render_template, Flask, request
import joblib
import pandas as pd 

from preprocessing import text_preprocessing

app = Flask(__name__)

model = joblib.load("model/model.pkl")


@app.route("/", methods=["GET", "POST"])
def home():

    prediction = None
    news = ""

    if request.method == "POST":

        news = request.form.get("News", "").strip()

        if news:

            cleaned_news = text_preprocessing(news)

            input_data = pd.DataFrame({
                "cleaned_combine": [cleaned_news],
                "title_lenght": [len(news)],
                "des_lenght": [0],
                "title_word_count": [len(news.split())],
                "des_word_count": [0]
            })


            predicted_class = model.predict(input_data)[0]

            categories = {
                1: "World",
                2: "Sports",
                3: "Business",
                4: "Sci/Tech"
            }

            prediction = categories.get(
                int(predicted_class),
                "Unknown"
            )

    return render_template(
        "index.html",
        prediction=prediction,
        news=news
    )


if __name__ == "__main__":
    app.run(debug=True)

from flask import Flask, render_template, request
from nltk.sentiment import SentimentIntensityAnalyzer
import cleantext
import re
import nltk

nltk.download('vader_lexicon')

app = Flask(__name__)

sia = SentimentIntensityAnalyzer()

def normalize_elongated_words(text):
    return re.sub(r'(.)\1{2,}', r'\1', text)

@app.route('/', methods=['GET', 'POST'])
def home():
    sentiment = ""
    score = 0
    cleaned_text = ""

    if request.method == 'POST':
        text = request.form['text']

        cleaned_text = cleantext.clean(
            text,
            lower=True,
            no_urls=True,
            no_emoji=True,
            no_numbers=True
        )

        cleaned_text = normalize_elongated_words(cleaned_text)

        scores = sia.polarity_scores(cleaned_text)
        score = scores['compound']

        if score > 0.05:
            sentiment = "Positive 😊"
        elif score < -0.05:
            sentiment = "Negative 😠"
        else:
            sentiment = "Neutral 😐"

    return render_template(
        'index.html',
        sentiment=sentiment,
        polarity=score,
        cleaned_text=cleaned_text
    )

@app.route('/libraries')
def libraries():
    return render_template('libraries.html')

@app.route('/detail')
def detail():
    return render_template('detail.html')

if __name__ == '__main__':
    app.run(debug=True)

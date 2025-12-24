📊 Sentiment Analysis Web Application

A simple Sentiment Analysis Web App built using Flask and NLTK that analyzes user-entered text and classifies it as Positive, Negative, or Neutral.
This project demonstrates the practical use of Natural Language Processing (NLP) techniques in a web-based environment.

🚀 Features

Web-based interface using Flask

Real-time sentiment analysis

Text preprocessing and cleaning

Sentiment classification:

😊 Positive

😐 Neutral

😠 Negative

Clean and simple UI using HTML & CSS

Beginner-friendly and easy to extend

🛠 Technologies Used

Python

Flask – Web framework

NLTK (VADER) – Sentiment analysis

CleanText – Text cleaning

HTML & CSS – Frontend design

pip install flask nltk clean-text
import nltk
nltk.download('vader_lexicon')


⚙️ How It Works

User enters text in the input box

Text is cleaned (lowercase, punctuation removal)

NLTK’s VADER Sentiment Analyzer calculates polarity scores

Based on the compound score:

> 0.05 → Positive

< -0.05 → Negative

Otherwise → Neutral

Result is displayed on the same page

🧠 Sentiment Classification Logic
Compound Score	Sentiment
> 0.05	Positive
< -0.05	Negative
Else	Neutral
🎯 Use Cases

Product review analysis

Social media sentiment detection

Feedback analysis

Academic NLP projects

Beginner Flask + NLP practice

📌 Limitations

Works best on short English text

No database storage (stateless analysis)

No grammar correction

Basic UI (can be improved)

🔮 Future Enhancements

Store past analyses in a database

Add grammar correction

Support multiple languages

Improve UI/UX

Deploy on cloud platforms

👨‍💻 Author

Saad Malik

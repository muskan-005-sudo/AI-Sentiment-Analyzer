# sentiment_analyzer.py
try:
    from textblob import TextBlob
except ImportError as exc:
    raise ImportError(
        "Missing dependency 'textblob'. Install dependencies with: "
        "pip install -r requirements.txt"
    ) from exc

import nltk

# Download required data (run once)
nltk.download('punkt', quiet=True)

def analyze_sentiment(text):
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity
    
    if polarity > 0.05:
        sentiment = "Positive 😊"
        score = "High" if polarity > 0.5 else "Moderate"
    elif polarity < -0.05:
        sentiment = "Negative 😞"
        score = "High" if polarity < -0.5 else "Moderate"
    else:
        sentiment = "Neutral 😐"
        score = "N/A"
    
    return {
        "text": text,
        "sentiment": sentiment,
        "polarity": round(polarity, 2),
        "confidence": score,
        "subjectivity": round(analysis.sentiment.subjectivity, 2)
    }

# Interactive version
if __name__ == "__main__":
    print("🤖 AI Sentiment Analyzer")
    print("Type 'quit' to exit\n")
    
    while True:
        text = input("Enter text to analyze: ")
        if text.lower() == 'quit':
            break
        result = analyze_sentiment(text)
        print(f"\nResult: {result['sentiment']}")
        print(f"Polarity: {result['polarity']}")
        print("-" * 40)
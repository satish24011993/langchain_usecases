from transformers import pipeline

# Load sentiment pipeline
sentiment_pipeline = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")

def analyze_sentiment(text):
    # Perform sentiment analysis
    result = sentiment_pipeline(text)
    sentiment = result[0]['label']
    score = result[0]['score']
    return sentiment, score

# text = "I love working with LangChain!"
# sentiment, confidence = analyze_sentiment(text)
# print(f"Text: {text}")
# print(f"Sentiment: {sentiment} Confidence: {confidence:.2f}")

def main():
    print('Welcome to the sentiment analysis chatbot!\nPlease enter a text to analyze its sentiment(type "exit" to quit).')
    while True:
        text = input('Enter text: ')
        if text.lower() == 'exit':
            print('Goodbye!')
            return
        sentiment, confidence = analyze_sentiment(text)
        print(f"Text: {text}")
        print(f"Sentiment: {sentiment} Confidence: {confidence:.2f}")

if __name__ == '__main__':
    main()
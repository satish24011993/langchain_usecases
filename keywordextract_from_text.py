from transformers import pipeline

# Load keyword extraction pipeline
# ner=named entity recognition
keyword_pipeline = pipeline("ner", model="ml6team/keyphrase-extraction-distilbert-inspec")

def extract_keywords(text):
    # Run the text through the keyword from the model output
    keywords = keyword_pipeline(text)
    extracted_keywords = [keyword['word'] for keyword in keywords]
    return extracted_keywords

text = "LangChain is a framework for building applications with language models. It helps in creating chatbots, question answering systems, keywords, summarization, and much more"

# keywords = extract_keywords(text)
# print(f"Text: {text}")
# print(f"Keywords: {keywords}")

def main():
    print('Welcome to the keyword extraction chatbot!\n')
    while True:
        text = input('Please enter a text to extract keywords(type "exit" to quit): ')
        print(f"Input text: {text}\n")
        if text.lower() == 'exit':
            print('Goodbye!')
            return
        keywords = extract_keywords(text)
        print(f"Extracted keywords: {keywords}")

if __name__ == '__main__':
    main()
    
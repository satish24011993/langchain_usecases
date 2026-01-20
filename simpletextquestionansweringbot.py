from transformers import pipeline


knowledge_base = """
LangChain is a framework for building applications with language models.
It helps in creating chatbots, question answering systems, keywords, summarization, and much more.
Langchain supports various model integrations and is great for handling bot simple and complex NLP tasks.
"""

# Load a question-answering pipeline
qa_pipeline = pipeline("question-answering", model="distilbert-base-cased-distilled-squad")

def answer_question(question, context=knowledge_base):

    # Define a question
    # question = "What is LangChain?"

    # Perform question-answering
    result = qa_pipeline(question=question, context=context)
    answer = result['answer']
    score = result['score']
    return answer, score

# question = 'What is LangChain?'

# answer, confidence = answer_question(question)
# print(f"Answer: {answer}")
# print(f"Confidence: {confidence:.2f}")

def main():
    print('Welcome to the question answering chatbot!\nPlease Ask a question(type "exit" to quit).')
    while True:
        question = input('Ask a question: ')
        if question.lower() == 'exit':
            print('Goodbye!')
            return
        answer, confidence = answer_question(question)
        print(f"Answer: {answer} Confidence: {confidence:.2f}")

if __name__ == '__main__':
    main()
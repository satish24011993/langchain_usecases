from transformers import pipeline

# Load chatbot pipeline
chatbot_pipeline = pipeline("text-generation", model="microsoft/DialoGPT-medium")

# Initialize memory storage
memory = {}

def chat_with_memory(user_input):
    # Check if the user mentions their name
    if "my name is" in user_input.lower():
        name = user_input.lower().split("my name is")[-1].strip().capitalize()
        memory['name'] = name
        print(f"Nice to meet you, {name}!")
    
    # Use memory in responses
    if 'name' in memory:
        response = chatbot_pipeline(f"Hello {memory['name']}, how can I help you?")
    else:
        response = chatbot_pipeline(user_input)
    return response[0]['generated_text']

# print(chat_with_memory("Hello!"))
# print(chat_with_memory('My name is Alice'))
# print(chat_with_memory('How are you?'))

def main():
    print('Welcome to the chatbot!\n')
    while True:
        user_input = input('You: ')
        if user_input.lower() == 'exit':
            print('Goodbye!')
            return
        response = chat_with_memory(user_input)
        print(f"Bot: {response}")

if __name__ == '__main__':
    main()
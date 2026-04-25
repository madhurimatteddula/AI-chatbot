import nltk
import random
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

# --- Download required data only first time) ---
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')

# --- Knowledge Base ---
data = {
    "hello": "Hi there!",
    "hi": "Hello!",
    "hey": "Hey!",
    "how are you": "I am doing great!",
    "what is python": "Python is a programming language.",
    "what is ai": "AI stands for Artificial Intelligence.",
    "what is chatbot": "A chatbot is a program that can talk with users.",
    "who are you": "I am an AI chatbot created using NLTK.",
    "ok":"Okay!",
    "Thank you":"My pleasure"
}

# --- Preprocess Function ---
def preprocess(text):
    tokens = word_tokenize(text.lower())
    stop_words = set(stopwords.words('english'))
    return [word for word in tokens if word.isalnum() and word not in stop_words]

# --- Response Function ---
def get_response(user_input):
    
    # Direct greeting handling (important fix)
    if user_input.lower() in ["hi", "hello", "hey"]:
        return random.choice(["Hello!", "Hi there!", "Hey!"])

    user_tokens = preprocess(user_input)

    best_match = None
    max_score = 0

    for question in data:
        question_tokens = preprocess(question)

        common = set(user_tokens).intersection(set(question_tokens))
        score = len(common)

        if score > max_score:
            max_score = score
            best_match = question

    if max_score > 0:
        return data[best_match]
    else:
        return "Sorry, I didn't understand that."

# --- Chatbot Function ---
def chatbot():
    print("🤖 Chatbot: Hello! Type 'bye' to exit.")

    while True:
        user_input = input("You: ")

        if user_input.lower() in ["bye", "exit", "quit"]:
            print("🤖 Chatbot: Goodbye!")
            break

        response = get_response(user_input)
        print("🤖 Chatbot:", response)

# --- Run Program ---
if __name__ == "__main__":
    chatbot()
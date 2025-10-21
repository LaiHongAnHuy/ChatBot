import random
import json
import nltk
from nltk.stem import WordNetLemmatizer

nltk.download('punkt')
nltk.download('wordnet')

lemmatizer = WordNetLemmatizer()

# Đọc dữ liệu hội thoại
with open('intents.json', 'r', encoding='utf-8') as f:
    intents = json.load(f)

def clean_sentence(sentence):
    words = nltk.word_tokenize(sentence.lower())
    words = [lemmatizer.lemmatize(w) for w in words]
    return words

def chatbot_response(user_input):
    for intent in intents['intents']:
        for pattern in intent['patterns']:
            if pattern.lower() in user_input.lower():
                return random.choice(intent['responses'])
    return "Mình chưa hiểu ý bạn 😅, bạn nói lại được không?"

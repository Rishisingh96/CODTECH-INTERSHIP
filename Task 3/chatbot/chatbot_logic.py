import nltk
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import random
import string
import re

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt_tab')
except LookupError:
    try:
        nltk.download('punkt_tab', quiet=True)
    except:
        # Fallback for older NLTK versions
        try:
            nltk.data.find('tokenizers/punkt')
        except LookupError:
            nltk.download('punkt', quiet=True)

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize

# Predefined responses and knowledge base
GREETING_INPUTS = ("hello", "hi", "greetings", "sup", "what's up", "hey", "good morning", "good afternoon", "good evening")
GREETING_RESPONSES = ["Hello! How can I help you today?", "Hi there! What can I do for you?", 
                      "Hey! Nice to meet you. How can I assist?", "Hello! I'm here to help."]

GOODBYE_INPUTS = ("bye", "goodbye", "see you", "farewell", "exit", "quit", "see ya")
GOODBYE_RESPONSES = ["Goodbye! Have a great day!", "See you later!", "Take care!", 
                     "Goodbye! Feel free to come back anytime."]

# Knowledge base - simple Q&A pairs
KNOWLEDGE_BASE = {
    "what is your name": ["I'm a chatbot assistant. You can call me ChatBot!", "I'm ChatBot, your friendly assistant."],
    "who are you": ["I'm a chatbot created to help answer your questions.", "I'm an AI assistant designed to assist you."],
    "what can you do": ["I can answer questions, have conversations, and help with various topics. What would you like to know?"],
    "how are you": ["I'm doing great, thank you for asking! How can I help you today?", "I'm fine, thanks! What can I do for you?"],
    "thank you": ["You're welcome!", "Happy to help!", "Anytime!", "Glad I could assist!"],
    "help": ["I'm here to help! You can ask me questions, have a conversation, or just chat. What would you like to know?"],
    "python": ["Python is a high-level programming language known for its simplicity and readability. It's great for web development, data science, AI, and more!"],
    "django": ["Django is a high-level Python web framework that encourages rapid development and clean, pragmatic design."],
    "chatbot": ["A chatbot is a computer program designed to simulate conversation with human users, especially over the Internet."],
    "weather": ["I don't have access to real-time weather data, but I'd be happy to help with other questions!"],
    "time": ["I don't have access to the current time, but I can help you with other things!"],
}


class ChatBot:
    def __init__(self):
        self.vectorizer = TfidfVectorizer()
        self.sent_tokens = []
        self.word_tokens = []
        self._initialize_knowledge_base()
        
    def _initialize_knowledge_base(self):
        """Initialize the knowledge base with sentences"""
        self.sent_tokens = []
        for key, responses in KNOWLEDGE_BASE.items():
            self.sent_tokens.append(key)
            self.sent_tokens.extend(responses)
        
        # Add greeting and goodbye responses
        self.sent_tokens.extend(GREETING_RESPONSES)
        self.sent_tokens.extend(GOODBYE_RESPONSES)
        
        # Tokenize sentences
        self.word_tokens = [word_tokenize(sent.lower()) for sent in self.sent_tokens]
        
    def _remove_noise(self, user_input):
        """Remove punctuation and convert to lowercase"""
        user_input = user_input.lower()
        user_input = re.sub(r'[^\w\s]', '', user_input)
        return user_input
    
    def _greeting(self, sentence):
        """Check if the user input is a greeting"""
        for word in sentence.split():
            if word.lower() in GREETING_INPUTS:
                return random.choice(GREETING_RESPONSES)
        return None
    
    def _goodbye(self, sentence):
        """Check if the user input is a goodbye"""
        for word in sentence.split():
            if word.lower() in GOODBYE_INPUTS:
                return random.choice(GOODBYE_RESPONSES)
        return None
    
    def _find_best_match(self, user_input):
        """Find the best matching response using TF-IDF and cosine similarity"""
        user_input = self._remove_noise(user_input)
        
        # Check knowledge base first
        for key, responses in KNOWLEDGE_BASE.items():
            if key in user_input or user_input in key:
                return random.choice(responses)
        
        # Use TF-IDF and cosine similarity
        try:
            # Fit vectorizer on knowledge base
            tfidf_matrix = self.vectorizer.fit_transform(self.sent_tokens)
            
            # Transform user input
            user_tfidf = self.vectorizer.transform([user_input])
            
            # Calculate cosine similarity
            similarities = cosine_similarity(user_tfidf, tfidf_matrix)
            max_similarity = np.max(similarities[0])
            
            # If similarity is high enough, return the best match
            if max_similarity > 0.2:
                best_match_index = np.argmax(similarities[0])
                return self.sent_tokens[best_match_index]
        except Exception as e:
            print(f"Error in similarity matching: {e}")
        
        return None
    
    def get_response(self, user_input):
        """Get response from the chatbot"""
        if not user_input or not user_input.strip():
            return "I didn't catch that. Could you please repeat?"
        
        user_input = user_input.strip()
        
        # Check for greeting
        greeting_response = self._greeting(user_input)
        if greeting_response:
            return greeting_response
        
        # Check for goodbye
        goodbye_response = self._goodbye(user_input)
        if goodbye_response:
            return goodbye_response
        
        # Try to find best match
        response = self._find_best_match(user_input)
        if response:
            return response
        
        # Default response if no match found
        default_responses = [
            "I'm not sure I understand. Could you rephrase that?",
            "That's interesting! Can you tell me more?",
            "I'm still learning. Could you ask me something else?",
            "I don't have information about that, but I'd be happy to help with other questions!",
        ]
        return random.choice(default_responses)


# Global chatbot instance
chatbot = ChatBot()


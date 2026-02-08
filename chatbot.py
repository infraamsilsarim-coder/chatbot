"""
AI Chatbot with NLP - CODTECH Internship Task 3
A simple yet effective chatbot using NLTK for natural language processing
"""

import nltk
from nltk.chat.util import Chat, reflections
import random

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)

# Define chatbot patterns and responses
patterns = [
    # Greetings
    (r'hi|hello|hey|hola', 
     ['Hello! How can I help you today?', 
      'Hi there! What can I do for you?', 
      'Hey! How are you doing?']),
    
    (r'how are you|how are you doing', 
     ['I\'m doing great, thank you for asking!', 
      'I\'m functioning perfectly! How about you?', 
      'All systems operational! How can I assist you?']),
    
    # Name queries
    (r'what is your name|who are you', 
     ['I\'m an AI chatbot created to assist you!', 
      'You can call me ChatBot. I\'m here to help!', 
      'I\'m your friendly AI assistant!']),
    
    # Help and capabilities
    (r'what can you do|help me|your capabilities', 
     ['I can answer questions, have conversations, and provide information on various topics!', 
      'I\'m here to chat with you and help with your queries!', 
      'I can discuss many topics - just ask me anything!']),
    
    # Time and date
    (r'what time|current time|what is the time', 
     ['I don\'t have access to real-time data, but you can check your device clock!', 
      'Please check your system time for accurate information.']),
    
    (r'what date|today\'s date|current date', 
     ['I don\'t have access to real-time data, but you can check your device calendar!', 
      'Please check your system date for accurate information.']),
    
    # Weather
    (r'weather|temperature|forecast', 
     ['I don\'t have access to weather data, but you can check a weather website or app!', 
      'For weather information, I recommend checking weather.com or your local weather service.']),
    
    # Personal questions
    (r'my name is (.*)', 
     ['Hello %1! Nice to meet you!', 
      'Hi %1! How can I help you today?', 
      'Great to meet you, %1!']),
    
    (r'i am (.*) years old', 
     ['That\'s interesting! %1 is a great age!', 
      'Cool! What would you like to talk about?']),
    
    (r'i (like|love) (.*)', 
     ['That\'s great! %2 is awesome!', 
      'Nice! I\'ve heard %2 is really good!', 
      'Interesting! Tell me more about %2.']),
    
    # Questions about AI
    (r'are you (.*)', 
     ['Yes, I am an AI chatbot!', 
      'I\'m an artificial intelligence designed to chat with you!', 
      'Indeed, I\'m an AI assistant!']),
    
    (r'do you (.*)', 
     ['As an AI, I don\'t have personal experiences, but I can discuss %1!', 
      'I\'m a chatbot, so I don\'t %1, but I can help you with information about it!']),
    
    # Jokes
    (r'tell me a joke|make me laugh|joke', 
     ['Why don\'t scientists trust atoms? Because they make up everything!', 
      'What do you call a bear with no teeth? A gummy bear!', 
      'Why did the scarecrow win an award? He was outstanding in his field!', 
      'What do you call a fake noodle? An impasta!']),
    
    # Thanks
    (r'thank you|thanks|thank', 
     ['You\'re welcome!', 
      'Happy to help!', 
      'Anytime! Feel free to ask more questions!', 
      'My pleasure!']),
    
    # Goodbye
    (r'bye|goodbye|see you|exit|quit', 
     ['Goodbye! Have a great day!', 
      'See you later! Take care!', 
      'Bye! Come back anytime!', 
      'Farewell! It was nice chatting with you!']),
    
    # Default response
    (r'(.*)', 
     ['I\'m not sure I understand. Can you rephrase that?', 
      'Interesting! Tell me more.', 
      'I see. What else would you like to know?', 
      'That\'s a good question! Can you provide more details?', 
      'I\'m still learning. Could you ask that differently?'])
]

def main():
    """Main function to run the chatbot"""
    print("=" * 60)
    print("AI CHATBOT WITH NLP ")
    print("=" * 60)
    print("\nWelcome! I'm your AI assistant.")
    print("Type 'bye', 'goodbye', 'exit', or 'quit' to end the conversation.\n")
    print("-" * 60)
    
    # Create chatbot instance
    chatbot = Chat(patterns, reflections)
    
    # Start conversation
    chatbot.converse()
    
    print("\n" + "=" * 60)
    print("Thank you for chatting! Goodbye!")
    print("=" * 60)

if __name__ == "__main__":
    main()

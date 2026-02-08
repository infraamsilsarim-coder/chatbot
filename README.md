# AI Chatbot with NLP - CODTECH Internship Task 3

A simple yet effective AI chatbot built using Python and NLTK (Natural Language Toolkit) that can answer user queries through natural language processing.

## Features

- **Natural Language Processing**: Uses NLTK for pattern matching and response generation
- **Multiple Conversation Topics**: Handles greetings, personal questions, jokes, and general queries
- **Pattern Recognition**: Recognizes user intent through regex patterns
- **Dynamic Responses**: Provides varied responses to keep conversations engaging
- **Easy to Use**: Simple command-line interface

## Installation

1. Install Python (3.7 or higher)
2. Install required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the chatbot:

```bash
python chatbot.py
```

## How It Works

The chatbot uses NLTK's `Chat` utility which implements pattern matching:
- User input is matched against predefined regex patterns
- When a match is found, the chatbot responds with one of the predefined responses
- Supports variable substitution (e.g., remembering user's name)

## Example Conversations

```
You: Hello
Bot: Hi there! What can I do for you?

You: My name is John
Bot: Hello John! Nice to meet you!

You: Tell me a joke
Bot: Why don't scientists trust atoms? Because they make up everything!

You: Thank you
Bot: You're welcome!

You: Bye
Bot: Goodbye! Have a great day!
```

## Technologies Used

- **Python**: Core programming language
- **NLTK**: Natural Language Processing library for pattern matching and chat utilities

## Deliverables

✅ Python script (`chatbot.py`)  
✅ Working chatbot with NLP capabilities  
✅ Requirements file for easy setup  
✅ Documentation

---

**CODTECH Internship - Task 3**  
*AI Chatbot with Natural Language Processing*

# Chatbot Projects

This repository contains two separate Python chatbot projects, each demonstrating how to build a simple conversational interface using different large language models: Google's Gemini and OpenAI's GPT-3.5 Turbo.

---

## Project 1: The Gemini Science Chatbot

This is a conversational chatbot designed to act as a friendly and engaging science tutor for kids. It uses the `gemini-1.5-flash` model, configured with a system instruction to explain complex scientific concepts in a fun, accessible, and relatable way. The conversation history is maintained within the session, allowing for a continuous and natural dialogue.

### How It Works

1. **API Configuration**: The script uses the `google.generativeai` library to communicate with the Gemini API. Your API key is used to authenticate the requests.
2. **Model and Persona**: A `GenerativeModel` is created with a `system_instruction` that guides the model to act as a humorous and kid-friendly science expert.
3. **Chat Session**: The script initializes a persistent `chat_session`, which is crucial for the chatbot to remember previous parts of the conversation.
4. **Interactive Loop**: A `while` loop runs continuously, taking user input, sending it to the API, and printing the response.

### Dependencies

* `google-generativeai`: The official library for interacting with the Gemini API.
* `python-dotenv`: Used for securely loading your API key from a `.env` file.

### Installation & Configuration

1. **Create a Gemini API Key**: Go to the [Google AI Studio website](https://aistudio.google.com/app/apikey) to create a new API key.
2. **Environment Variable Setup**: Create a `.env` file in the same directory as the script. Add the following line, replacing `YOUR_API_KEY` with your actual key: ```
    GEMINI_API_KEY=YOUR_API_KEY


# Project 2
    Simple Python Chatbot
This is a simple, command-line chatbot built with Python and the OpenAI API. It allows for a continuous conversation by maintaining a history of the messages exchanged, providing context for each new response.

Features
Continuous Conversation: The chatbot remembers previous messages in the current session.

OpenAI API Integration: It uses the gpt-3.5-turbo model for natural language understanding and generation.

Easy to Use: Run it from your terminal and start chatting immediately.

Prerequisites
Before you begin, ensure you have the following:

Python 3.6+ installed.

An OpenAI Account and an API Key. You can get one from the OpenAI Platform.

Setup
Install the OpenAI Python Library

Open your terminal or command prompt and run the following command:

pip install openai

Set Your API Key

For security, it's highly recommended to set your API key as an environment variable.

macOS/Linux:

export OPENAI_API_KEY='your_api_key_here'

Windows:

setx OPENAI_API_KEY 'your_api_key_here'

Alternative (Less Secure): You can also directly put your API key in the chatbot.py file by replacing os.getenv("OPENAI_API_KEY") with your key string: openai.api_key = "your_api_key_here".

How to Run the Chatbot
Save the Python script as chatbot.py (assuming you have already received the code from our previous interaction).

Open your terminal or command prompt and navigate to the directory where you saved the file.

Run the script with the following command:

python chatbot.py

How It Works
The script initializes an empty list to store the conversation history. Each time you send a message, it adds your message to this list and then sends the entire list to the OpenAI API. This allows the model to "remember" the context of the conversation. The chatbot's reply is then appended to the list, so the memory grows with each turn.

To end the chat, simply type quit or exit.
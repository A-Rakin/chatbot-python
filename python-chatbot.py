import openai

# Replace with your actual OpenAI API key
openai.api_key = "YOUR-API_KEY_HERE"

# Conversation history
conversation_history = []

def custom_gpt(prompt):
    # Add user message to history
    conversation_history.append({"role": "user", "content": prompt})
    
    try:
        response = openai.ChatCompletion.create(
            model="gpt 3.5-turbo",
            messages=conversation_history
        )
        # Get assistant reply
        assistant_reply = response.choices[0].message["content"].strip()
        
        # Add assistant reply to history
        conversation_history.append({"role": "assistant", "content": assistant_reply})
        
        return assistant_reply

    except openai.error.RateLimitError:
        return " API quota exceeded. Please try again later."
    except Exception as e:
        return f" An error occurred: {str(e)}"

if __name__ == "__main__":
    print("Chatbot (type 'quit' or 'exit' to stop)")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["quit", "exit", "bye"]:
            print("Chatbot: Bye!")
            break
        
        response = custom_gpt(user_input)
        print("Chatbot:", response)

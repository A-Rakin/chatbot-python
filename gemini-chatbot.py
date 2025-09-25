import os
import google.generativeai as genai


from dotenv import load_dotenv
load_dotenv()

# Replace the line below with your actual, full API key
# Note: This is an example, and the prefix 'AIzaSy' is typically correct.
GEMINI_API_KEY_DIRECT = 'AIzaSyAwo67VtY9NoGwkLuFomaEoQTG1h6XiQHo' 

# Change this line to use your hardcoded variable instead of os.getenv()
# genai.configure(api_key=os.getenv("GEMINI_API_KEY")) 
genai.configure(api_key=GEMINI_API_KEY_DIRECT)


# Create the model

generation_config = {
  "temperature": 0,
  "top_p": 0.95,
  "top_k": 64,
  "max_output_tokens": 8192,
  "response_mime_type": "text/plain",
}
safety_settings = [
  {
    "category": "HARM_CATEGORY_HARASSMENT",
    "threshold": "BLOCK_NONE",
  },
  {
    "category": "HARM_CATEGORY_HATE_SPEECH",
    "threshold": "BLOCK_MEDIUM_AND_ABOVE",
  },
  {
    "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
    "threshold": "BLOCK_MEDIUM_AND_ABOVE",
  },
  {
    "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
    "threshold": "BLOCK_MEDIUM_AND_ABOVE",
  },
]

model = genai.GenerativeModel(
  model_name="gemini-1.5-flash",
  safety_settings=safety_settings,
  generation_config=generation_config,
  system_instruction="You are an expert at teaching science to kids. Your task is to engage in conversations about science and answer questions. Explain scientific concepts so that they are easily understandable. Use analogies and examples that are relatable. Use humor and make the conversation both educational and interesting. Ask questions so that you can better understand the user and improve the educational experience. Suggest way that these concepts can be related to the real world with observations and experiments.",
)



chat_session = model.start_chat(
    history=[]
)

print("Gemini: Hello, how can I help you?")
print()


while True:

    user_input = input("You: ")
    print()

    response = chat_session.send_message(user_input)

    model_response = response.text

    print(f'Gemini: {model_response}')
    print()


    chat_session.history.append({"role": "user", "parts": [user_input]})
    chat_session.history.append({"role": "model", "parts": [model_response]})
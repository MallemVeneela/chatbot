pip install google-generativeai python-dotenv
import os
import google.generativeai as genai

# 🔑 Directly set your API key (safe for Colab testing, but don’t share it)
API_KEY = "AIzaSyA5be2P112vQ1DK3a36nsTecyRWYpDJ2Ys"

# Configure Gemini with API key
genai.configure(api_key=API_KEY)

# Create a chat model instance
model = genai.GenerativeModel("gemini-1.5-flash")
chat = model.start_chat(history=[])

print("🤖 Gemini Chatbot is ready! (type 'exit' to quit)\n")

while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit"]:
        print("Gemini: Goodbye! 👋")
        break

    # Send input to Gemini and get response
    response = chat.send_message(user_input)

    # Show the chatbot reply
    print("Gemini:", response.text)

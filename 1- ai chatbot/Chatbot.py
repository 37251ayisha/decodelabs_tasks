import random
from datetime import datetime

print("🤖 ====================================")
print("      Welcome to AI Chatbot")
print("🤖 ====================================")
print("Type 'bye' to exit the chatbot.\n")

jokes = [
    "Why did the computer go to school? To improve its bytes!",
    "Why was the computer cold? Because it left its Windows open!",
    "Why do programmers prefer dark mode? Because light attracts bugs!"
]

while True:

    user_input = input("You: ").lower()

    if user_input in ["hello", "hi", "hey"]:
        print("Bot: Hello! How are you today? 😊")

    elif "im good how are you" in user_input:
        print("Bot: I am doing great! Thanks for asking.")

    elif "your name" in user_input:
        print("Bot: My name is Nova AI Chatbot 🤖")

    elif "who created you" in user_input:
        print("Bot: I was created by an AI Intern at DecodeLabs.")

    elif "time" in user_input:
        current_time = datetime.now().strftime("%I:%M %p")
        print("Bot: Current time is", current_time)

    elif "date" in user_input:
        current_date = datetime.now().strftime("%d-%m-%Y")
        print("Bot: Today's date is", current_date)

    elif "ai" in user_input:
        print("Bot: Artificial Intelligence is the simulation of human intelligence by machines.")

    elif "python" in user_input:
        print("Bot: Python is a popular programming language used in AI and Machine Learning.")

    elif "joke" in user_input:
        print("Bot:", random.choice(jokes))

    elif "motivate me" in user_input:
        print("Bot: Keep learning and never stop coding! 🚀")

    elif user_input == "help":
        print("\nBot: You can try these commands:")
        print("- hello")
        print("- how are you")
        print("- tell me a joke")
        print("- what is AI")
        print("- what is python")
        print("- time")
        print("- date")
        print("- motivate me")
        print("- bye\n")

    elif "weather" in user_input:
        city = input("Bot: Which city are you asking about? ")

        if city.lower() == "bangalore":
            print("Bot: Bangalore weather is usually pleasant 🌤️")

        elif city.lower() == "delhi":
            print("Bot: Delhi can be very hot during summer ☀️")

        else:
            print("Bot: Sorry, I don't have weather data for that city.")

    elif user_input == "bye":
        print("Bot: Goodbye! Have an amazing day 🚀")
        break

    else:
        print("Bot: Sorry, I didn't understand that.")
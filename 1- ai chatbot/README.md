# 🤖 AI Chatbot Project

## 📌 Overview

This is a simple rule-based AI chatbot built using Python.
The chatbot interacts with users through predefined keyword-based responses such as greetings, jokes, time/date, motivational messages, and basic AI explanations.

It runs in a continuous loop until the user types **"bye"**.

---

## 🚀 Features

* Greeting responses (hello, hi, hey)
* Friendly conversation handling
* Tells random jokes 😂
* Displays current time ⏰
* Displays current date 📅
* AI and Python explanations 🤖🐍
* Motivational messages 🚀
* Basic weather responses (city-based logic)
* Help menu for available commands
* Exit system using "bye"

---

## 🧠 How It Works

The chatbot works using a rule-based logic system:

* Takes user input using `input()`
* Converts input to lowercase for consistency
* Uses `if-elif-else` conditions to match keywords
* Returns predefined responses based on matching conditions
* Uses `random` module for jokes
* Uses `datetime` module for time and date

---

## 🛠️ Technologies Used

* Python 3
* Built-in `random` module
* Built-in `datetime` module

---

## 📂 Project Structure

```
ai-chatbot/
│
├── chatbot.py
├── README.md
├── bug ai chatbot.py
├── AI Chatbot Documentation.pdf
└── screenshots
```

---

## 💬 Example Interaction

```
You: hello
Bot: Hello! How are you today? 😊

You: joke
Bot: Why was the computer cold? Because it left its Windows open!

You: time
Bot: Current time is 03:20 PM

You: bye
Bot: Goodbye! Have an amazing day 🚀
```

---

## ⚠️ Limitations

* Rule-based system (not AI/ML-based)
* Cannot understand complex sentences
* Limited responses based on predefined conditions
* Weather data is not real-time

---

## 🔮 Future Improvements

* Integrate AI/ML for smart responses
* Add NLP-based understanding
* Connect real-time weather API
* Add voice assistant feature
* Build GUI chatbot interface

---

## 👨‍💻 Author

Ayisha Sana Parveena
Created by an AI Intern at DecodeLabs 🚀

---
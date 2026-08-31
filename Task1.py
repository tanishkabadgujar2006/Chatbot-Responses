# 3 :: while loop, conditionals, variables 

# data
data = {
    "hello": "Hii there.",
    "hi": "Hello! How can I help you?",
    "hey": "Hey! Nice to meet you.",
    "good morning": "Good morning! Have a great day.",
    "good afternoon": "Good afternoon! How can I help you?",
    "good evening": "Good evening! How are you?",
    "how are you": "I'm doing great! Thanks for asking.",
    "what is your name": "I'm your virtual assistant.",
    "who are you": "I'm a simple chatbot here to help you.",
    "what can you do": "I can answer simple questions and chat with you.",
    "thanks": "You're welcome!",
    "thank you": "You're very welcome!",
    "welcome": "Thank you!",
    "help": "Sure! What do you need help with?",
    "how old are you": "I'm an AI, so I don't have an age.",
    "nice to meet you": "Nice to meet you too!",
    "good night": "Good night! Sleep well.",
    "see you": "See you later!",
    "bye": "Bye and take care.",
    "goodbye": "Goodbye! Have a wonderful day.",
    "sorry": "No worries! It's completely fine.",
    "yes": "Great!",
    "no": "Okay, no problem.",
    "what's up": "Not much! I'm here to chat with you.",
    "tell me a joke": "Why did the computer go to the doctor? Because it had a virus!",
    "i love you": "That's sweet! I'm happy to chat with you.",
    "who created you": "I was created using artificial intelligence.",
    "are you a robot": "I'm a chatbot powered by AI.",
    "what time is it": "You can check the current time on your device.",
    "have a nice day": "Thank you! You have a great day too."
}

while True:

    user_input = input("Enter a query: ").lower()

    #conditionals

    if user_input in data:
        print(data[user_input])

    else:
        print("I didn't get that.")
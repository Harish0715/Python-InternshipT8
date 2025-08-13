
print("Hello! I am your chatbot. Type 'bye' to exit.")

while True:
    user_input = input("You: ").lower()

    if user_input == "hi" or user_input == "hello":
        print("Bot: Hello! How can I help you?")
    elif "how are you" in user_input:
        print("Bot: I'm doing great! Thanks for asking.")
    elif "your name" in user_input:
        print("Bot: I'm a simple chatbot made using Python.")
    elif "bye" in user_input:
        print("Bot: Goodbye! Have a nice day.")
        break
    else:
        print("Bot: Sorry, I didn't understand that.")

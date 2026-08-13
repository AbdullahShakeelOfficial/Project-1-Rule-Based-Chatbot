print(" Welcome to My Rule-Based Chatbot!")
print("I can respond to greetings, simple questions, and a few commands.")
print("Type 'help' to see what I can do.")
print("Type 'bye', 'exit', or 'quit' to end the chat.")

while True:
    user_input = input("\nYou: ").lower().strip()

    # Greetings
    if user_input in ["hello", "hi", "hey"]:
        print("Bot: Hello! It's nice to talk with you.")

    # How are you
    elif user_input in ["how are you", "how are you doing"]:
        print("Bot: I'm doing great! Thanks for asking.")

    # Bot's name
    elif user_input in ["what is your name", "your name"]:
        print("Bot: I'm a rule-based AI chatbot.")

    # What the chatbot can do
    elif user_input in ["what can you do", "help"]:
        print("Bot: I can respond to greetings and simple predefined questions.")
        print("Bot: Try asking me how I am or what my name is.")

    # Thank you
    elif user_input in ["thanks", "thank you"]:
        print("Bot: You're welcome!")

    # Goodbye
    elif user_input in ["bye", "goodbye", "exit", "quit"]:
        print("Bot: Goodbye! Have a great day!")
        break

    # Unknown input
    else:
        print("Bot: Sorry, I don't understand that yet.")
        print("Bot: Type 'help' to see what I can do.")
print(" Welcome to My Chatbot!")
print("You can ask me simple questions like 'hello', 'how are you ', or 'what is your name'.")
print("Type 'bye', 'exit', or 'quit' to end the chat.")

while True:
    user_input = input("You: ").lower().strip()

    if user_input == "hello" or user_input == "hi":
        print("Bot: Hello! How can I help you?")

    elif user_input == "how are you":
        print("Bot: I'm doing great! Thanks for asking.")

    elif user_input == "what is your name":
        print("Bot: I'm an chatbot.")

    elif user_input == "bye" or user_input == "exit" or user_input == "quit":
        print("Bot: Goodbye! Have a great day!")
        break

    else:
        print("Bot: Sorry, I don't understand that yet.")
# Rule-Based AI Chatbot

A simple rule-based chatbot developed in Python as part of the DecodeLabs Artificial Intelligence Internship — Project 1.

## Project Overview

This project demonstrates the fundamentals of rule-based artificial intelligence using Python control flow and decision-making logic.

The chatbot accepts user input and provides predefined responses based on specific rules. It runs continuously until the user enters an exit command.

## Features

* Responds to common greetings such as `hello`, `hi`, and `hey`
* Responds to simple questions
* Provides information about its capabilities
* Handles thank-you messages
* Supports `bye`, `goodbye`, `exit`, and `quit` commands
* Runs continuously using a `while` loop
* Handles unrecognized inputs with a default response
* Uses `if`, `elif`, and `else` decision-making logic

## Technologies Used

* Python 3
* Git
* GitHub
* Visual Studio Code

## How It Works

The chatbot follows a simple rule-based approach:

1. The user enters a message.
2. The input is converted to lowercase and extra spaces are removed.
3. The chatbot compares the input against predefined conditions.
4. The appropriate response is displayed.
5. The conversation continues until an exit command is entered.

## How to Run

Make sure Python is installed on your computer.

Clone or download this repository, open the project folder in a terminal, and run:

```bash
python chatbot.py
```

## Example Conversation

```text
 Welcome to My Rule-Based Chatbot!
I can respond to greetings, simple questions, and a few commands.
Type 'help' to see what I can do.
Type 'bye', 'exit', or 'quit' to end the chat.

You: hello
Bot: Hello! It's nice to talk with you.

You: how are you
Bot: I'm doing great! Thanks for asking.

You: what is your name
Bot: I'm a rule-based AI chatbot.

You: bye
Bot: Goodbye! Have a great day!
```

## Project Requirements

This project demonstrates:

* Greeting handling
* Exit command handling
* Predefined responses
* `if/elif/else` logic
* Continuous execution using a loop
* Basic control flow and decision-making

## Future Improvements

Possible future improvements include:

* Adding more conversational rules
* Supporting more user questions
* Adding a larger predefined response set
* Creating a graphical user interface
* Improving natural language handling

## Author

**Hafiz Abdullah Shakeel**

Artificial Intelligence Intern

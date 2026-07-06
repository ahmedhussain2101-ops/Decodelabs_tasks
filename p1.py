def chatbot_response(user_input):
    message = user_input.lower().strip()

    if message in ["hi", "hello", "hey"]:
        return "Hello! I am your rule-based chatbot. How can I help you?"
    elif message in ["bye", "exit", "quit"]:
        return "Goodbye! Thanks for chatting."
    elif "name" in message:
        return "My name is RuleBot."
    elif "how are you" in message:
        return "I am doing great! Thanks for asking."
    elif "help" in message:
        return "You can greet me, ask my name, ask how I am, or type 'bye' to exit."
    elif "weather" in message:
        return "I cannot check live weather, but I hope it is nice where you are."
    elif "joke" in message:
        return "Why did the computer go to the doctor? Because it had a virus!"
    else:
        return "Sorry, I do not understand that. Try asking for help."


def main():
    print("Rule-Based AI Chatbot")
    print("Type 'bye', 'exit', or 'quit' to end the chat.")

    while True:
        user_input = input("You: ")
        response = chatbot_response(user_input)
        print("Bot:", response)

        if user_input.lower().strip() in ["bye", "exit", "quit"]:
            break


if __name__ == "__main__":
    main()
print("Mini Chatbot is running...")
print("Type 'exit' to end the chat")

responses = {
    "hi": "Hello! How can I help you?",
    "hello": "Hi there! What can I do for you?",
    "how are you": "I'm doing great! Thanks for asking.",
    "what is your name": "I am a Mini Chatbot.",
    "bye": "Goodbye! Have a nice day."
}

while True:
    user_input = input("You: ").lower()

    if user_input == "exit":
        print("Chatbot: Bye! See you soon.")
        break

    found = False
    for key in responses:
        if key in user_input:
            print("Chatbot:", responses[key])
            found = True
            break

    if not found:
        print("Chatbot: Sorry, I didn't understand that.")

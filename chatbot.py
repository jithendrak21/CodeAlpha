print("=" * 40)
print("       WELCOME TO PYTHON CHATBOT")
print("=" * 40)

def chatbot_response(message):

    message = message.lower().strip()

    if message == "hello" or message == "hi":
        return "Hello! How can I help you?"

    elif message == "how are you":
        return "I'm fine, thanks! How are you?"

    elif message == "what is your name":
        return "I'm Python Chatbot."

    elif message == "what can you do":
        return "I can answer simple predefined questions."

    elif message == "who created you":
        return "I was created using Python programming."

    elif message == "bye":
        return "Goodbye! Have a great day!"

    else:
        return "Sorry, I don't understand that. Try something else."


while True:

    user_input = input("\nYou: ")

    response = chatbot_response(user_input)

    print("Bot:", response)

    if user_input.lower().strip() == "bye":
        break
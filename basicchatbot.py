print("====== SIMPLE CHATBOT ======")
print("Type 'bye' to stop the chat.\n")

while True:

    user_message = input("You : ").lower()

    # Chatbot replies
    if user_message == "hello":
        print("Bot : Hi! Welcome.")

    elif user_message == "how are you":
        print("Bot : I am fine. How are you?")

    elif user_message == "what is your name":
        print("Bot : My name is Python Bot.")

    elif user_message == "who created you":
        print("Bot : I was created using Python.")

    elif user_message == "bye":
        print("Bot : Goodbye! Have a nice day.")
        break

    else:
        print("Bot : Sorry, I don't understand.")
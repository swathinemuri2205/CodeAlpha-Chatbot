while True:
    user = input("you: ").lower()
    if user == "hello":
        print("Bot: Hi!")
    elif user == "how are you":
        print("Bot: I'm fine, Thanks!")
    elif user == "bye":
        print("Bot: Goodbye!")
        break
    elif user =="hey":
        print("Bot: hey! how is your day?")
    elif user == "nice":
        print("Bot: That's good to hear!")
    else:
        print("Bot: Sorry, I don't understand.")
        
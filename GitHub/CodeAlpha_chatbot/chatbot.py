# Simple Chatbot Program

def chatbot():
    print("Chatbot: Hello! I'm your simple chatbot. Type 'bye' to exit.\n")
    
    while True:
        user_input = input("You: ").lower()  # take input in lowercase
        
        if user_input == "hi":
            print("Chatbot: Hello!")
        elif user_input == "how are you":
            print("Chatbot: I'm fine, thanks!")
        elif user_input == "thanks":
            print("Chatbot: You're welcome!")
        elif user_input == "bye":
            print("Chatbot: Goodbye! Have a great day!")
            break  # exit loop
        else:
            print("Chatbot: Sorry, I don't understand that.")

# Run chatbot
chatbot()
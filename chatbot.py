def simple_chatbot():
    print("Chatbot: Hello! Main aapka rule-based assistant hoon. (Type 'bye' to exit)")
    
    while True:
        user_input = input("You: ").lower().strip()
        
        if user_input == "bye":
            print("Chatbot: Goodbye!")
            break
        elif user_input == "hello" or user_input == "hi":
            print("Chatbot: Hi!")
        elif user_input == "how are you":
            print("Chatbot: I'm fine, thanks!")
        else:
            print("Chatbot: Maazrat, main sirf predefined replies de sakta hoon.")

if __name__ == "__main__":
    simple_chatbot()
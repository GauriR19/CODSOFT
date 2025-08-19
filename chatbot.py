# chatbot with rule-cased responses

def chatbot():
    print("Chatbot: Hello! I'm here to help you.")
    user_name= input("Chatbot: Before we start, what your name? ")
    print(f"Chatbot: Nice to meet you, {user_name}! Type 'bye' or 'exit' to end the chat.\n ")

    while True:
        user_input = input(f"{user_name}: ").lower()

        if user_input in ["bye","exit"]:
            print("Chatbot: Goodbye! Have a nice day")
            break

        elif "hello" in user_input or "hi" in user_input:
            print(f"Chatbot: Hi {user_name}! how can i help you today?")

        elif "your name" in user_input:
            print(f"Chatbot: My name is Chatbot. And yours {user_name},right??")

        elif "how are you" in user_input :
            print("Chatbot:I'm doing great, thanks for asking! what about you?")

        elif "time" in user_input :
            from datetime import datetime
            now= datetime.now().strftime("%H:%M:%S")
            print(f"Chatbot: The current time is {now}")

        else:
            print("Chatbot: Sorry, I didn't know!! ")


if __name__=="__main__":
    chatbot()

        
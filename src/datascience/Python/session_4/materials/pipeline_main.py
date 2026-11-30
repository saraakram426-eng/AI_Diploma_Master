from chatbot import get_response

def main_1():
    print("chatbot : hi how can i help you?")
    while True:
        user_input = input("user : ").lower().strip()
        response = get_response(user_input)
        print("chatbot :", response)
        if user_input == "goodbye":
            break

if __name__ == "__main__":
    main_1() 
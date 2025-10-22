import json
import random

# Load responses from JSON file
with open("responses.json", "r") as file:
    responses = json.load(file)

def get_response(user_input):
    user_input = user_input.lower()
    for key in responses.keys():
        if key in user_input:
            return responses[key]
    default_responses = [
        "Sorry, I don't understand that.",
        "Can you ask something else?",
        "I'm learning new things every day!"
    ]
    return random.choice(default_responses)

def chat():
    print("Chatbot: Hello! Type 'bye' to exit.")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "bye":
            print("Chatbot: Goodbye! Have a great day!")
            break
        response = get_response(user_input)
        print(f"Chatbot: {response}")

if __name__ == "__main__":
    chat()

"""
Task 4: Basic Chatbot
CodeAlpha Internship
Author: Pratik Subhashchandra Pal
"""

import time
import random

def chatbot():
    # Predefined responses
    responses = {
        "hello": ["Hi there! 👋", "Hello! How can I help you?", "Hey! Nice to see you!"],
        "hi": ["Hello! 👋", "Hi there!", "Hey! How are you?"],
        "how are you": ["I'm doing great, thanks! 😊", "I'm fine! How about you?", "All good! What about you?"],
        "what is your name": ["I'm CodeAlpha Bot! 🤖", "My name is ChatBot!", "I'm your virtual assistant!"],
        "who created you": ["I was created by CodeAlpha! 🚀", "CodeAlpha built me!", "I'm a CodeAlpha project!"],
        "what can you do": ["I can chat with you and help with basic queries!", "I'm a simple rule-based chatbot!", "I can answer your basic questions!"],
        "bye": ["Goodbye! Have a great day! 👋", "Bye! See you later!", "Take care! 😊"],
        "thank you": ["You're welcome! 😊", "Happy to help!", "Anytime!"],
        "good morning": ["Good morning! 🌅", "Morning! Have a great day!", "Good morning to you too!"],
        "good night": ["Good night! Sleep well! 🌙", "Night night! 😴", "Sweet dreams!"],
        "help": ["I can respond to greetings, questions about me, and more!", "Type 'bye' to exit.", "Ask me anything!"]
    }
    
    # Default responses
    default_responses = [
        "I'm not sure I understand. Can you rephrase? 🤔",
        "Interesting! Tell me more.",
        "I'm still learning! 🤖",
        "That's cool! 😊",
        "Hmm, I don't have an answer for that yet.",
        "Let me think... 🤔 I'm not sure!"
    ]
    
    print("\n" + "="*50)
    print("🤖 CODEALPHA CHATBOT")
    print("="*50)
    print("Type 'bye' to exit")
    print("Try: hello, how are you, what is your name, help")
    print("="*50 + "\n")
    
    time.sleep(0.5)
    print("🤖: Hi there! I'm your friendly chatbot. How can I help you today?\n")
    
    while True:
        user_input = input("You: ").strip().lower()
        
        if not user_input:
            print("🤖: Please say something! 😊\n")
            continue
        
        if user_input == "bye" or user_input == "exit" or user_input == "quit":
            print(random.choice(responses["bye"]))
            break
        
        # Check for matches
        matched = False
        for key in responses:
            if key in user_input:
                print(f"🤖: {random.choice(responses[key])}\n")
                matched = True
                break
        
        if not matched:
            print(f"🤖: {random.choice(default_responses)}\n")
            print("💡 Try: hello, how are you, what is your name, help\n")

if __name__ == "__main__":
    chatbot()


responses = {
    # Greetings
    "hello"         : "Hello! 👋 Welcome to DecodeLabs Chatbot!",
    "hi"            : "Hi there! 😊 How can I help you today?",
    "hey"           : "Hey! 🤖 What's on your mind?",
    "good morning"  : "Good morning! ☀️ Hope you have a great day!",
    "good evening"  : "Good evening! 🌙 How can I assist you tonight?",

    # About
    "who are you"       : "I'm DecodBot 🤖 — a Rule-Based AI Chatbot built at DecodeLabs.",
    "what are you"      : "I'm a Rule-Based Chatbot. I use a dictionary for O(1) speed lookups!",
    "what is decodelabs": "DecodeLabs is an AI training program in Greater Lucknow, India 📍.",

    # AI Concepts
    "what is ai"            : "AI is the simulation of human intelligence in machines 🧠.",
    "what is rule based ai" : "Rule-Based AI uses explicit if-else logic — 100% deterministic! ⚙️",
    "what is machine learning": "ML is AI that learns from data instead of explicit rules 📊.",
    "what is a chatbot"     : "A chatbot simulates conversation with users. Like me! 🤖",
    "what is python"        : "Python 🐍 is the top programming language for AI and data science.",
    "what is a dictionary"  : "A Python dictionary stores key-value pairs with O(1) lookup speed 📚.",

    # Project
    "what is project 1" : "Project 1 is this Rule-Based AI Chatbot — control flow + logic 🚀.",
    "what is ipo"       : "IPO = Input → Process → Output. The blueprint for AI systems.",
    "what is sanitization": "Cleaning input with .lower().strip() so 'HELLO' == 'hello' == 'Hello'.",

    # Help
    "help"          : "Topics: greetings / AI concepts / project info / jokes. Just type!",
    "what can you do": "I can chat and answer questions. Type 'help' for topics!",

    # Motivation
    "motivate me"   : "You're building the foundation of AI! 💪 Every rule you write matters.",
    "i am tired"    : "Take a break ☕ then come back stronger. You've got this!",

    # Fun
    "joke"          : "Why do programmers prefer dark mode? Light attracts bugs! 🐛😄",
    "tell me a joke": "Why did the AI go to school? To improve its learning rate! 🎓",

    # Farewell
    "bye"       : "Goodbye! 👋 Keep building amazing things at DecodeLabs!",
    "goodbye"   : "See you! 🚀 Remember: every expert was once a beginner.",
    "thanks"    : "You're welcome! 😊 Happy to help.",
    "thank you" : "Anytime! 🙌 That's what I'm here for.",
}

FALLBACK = "🤔 I don't understand that. Type 'help' to see what I can do!"

# ── PHASE 1 : INPUT & SANITIZATION ─────────────────────────
def get_clean_input():
    raw_input = input("You: ")
    clean_input = raw_input.lower().strip()
    return clean_input

# ── PHASE 2 : PROCESS (Intent Matching) ────────────────────
def get_response(clean_input):
    reply = responses.get(clean_input, FALLBACK)
    return reply

# ── PHASE 3 : OUTPUT (Response Generation) ─────────────────
def show_response(reply):
    print(f"Bot: {reply}\n")

# ── THE HEARTBEAT : INFINITE LOOP ──────────────────────────
def run_chatbot():
    print("=" * 50)
    print("   DecodeLabs Rule-Based AI Chatbot 🤖")
    print("   Type 'exit' to quit")
    print("=" * 50)
    print()

    while True:
        # Phase 1 - Input & Sanitization
        user_input = get_clean_input()

        # Exit Strategy (Kill Command)
        if user_input == "exit" or user_input == "quit":
            print("Bot: Goodbye! 👋 Session ended. Keep coding! 🚀")
            break

        # Phase 2 - Process
        reply = get_response(user_input)

        # Phase 3 - Output
        show_response(reply)

# ── ENTRY POINT ─────────────────────────────────────────────
if __name__ == "__main__":
    run_chatbot()
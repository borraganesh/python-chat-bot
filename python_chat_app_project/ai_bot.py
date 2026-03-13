
def get_ai_response(message):
    message = message.lower()

    if "hello" in message or "hi" in message:
        return "Hello! How can I help you today?"
    elif "how are you" in message:
        return "I'm just code, but thanks for asking."
    elif "python" in message:
        return "Python is great for networking, AI, and automation."
    elif "bye" in message:
        return "Goodbye!"
    else:
        return "Interesting... tell me more."

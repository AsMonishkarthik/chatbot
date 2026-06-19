
def get_response(message):

    message = message.lower()

    if "python" in message:
        return "Python is a popular programming language"
    elif "django" in message:
        return "Django is a python web framework."
    elif "interview" in message:
        return "Prepare self introduction and project explanation"
    
    return "Sorry, i don't understand"
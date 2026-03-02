import random
movies = {
    "sci-fi": ["Interstellar", "Inception", "The Matrix", "Gravity"],
    "romance": ["The Notebook", "La La Land", "Titanic", "Me Before You"],
    "action": ["John Wick", "Mad Max: Fury Road", "Avengers: Endgame", "Mission Impossible"],
    "comedy": ["3 Idiots", "The Hangover", "Home Alone", "Jathi Ratnalu"],
    "horror": ["The Conjuring", "IT", "A Quiet Place", "Annabelle"]
}

waiting_for_genre = False

def chatbot(user_input):
    global waiting_for_genre
    user_input = user_input.lower().strip()
    if any(word in user_input for word in ["bye", "exit", "quit", "goodbye"]):
        return "Goodbye! Have a nice day"
    if any(word in user_input for word in ["hello", "hi", "hey", "hii", "yo"]):
        return random.choice([
            "Hello! How can I help you today?",
            "Hi there! What can I do for you?",
            "Hey! Ask me anything!"
        ])
    if "how are you" in user_input:
        return random.choice([
            "I'm doing great! Thanks for asking",
            "I'm good, How about you?",
            "All good here!"
        ])
    if "your name" in user_input or "who are you" in user_input:
        return "I am a simple rule-based chatbot"
    if "help" in user_input:
        return "I can greet you, chat, and recommend movies. Try typing: 'recommend a movie'"
    if any(word in user_input for word in ["thanks", "thank you", "thx"]):
        return "You're welcome"
    if "recommend" in user_input or "suggest" in user_input:
        waiting_for_genre = True
        return "Sure! What genre do you prefer? (Sci-Fi, Romance, Action, Comedy, Horror)"
    if waiting_for_genre:
        waiting_for_genre = False
        genre = user_input.replace(" ", "").replace("-", "")
        genre_map = {
            "scifi": "sci-fi",
            "sciencefiction": "sci-fi",
            "romantic": "romance",
            "action": "action",
            "comedy": "comedy",
            "horror": "horror"
        }

        if genre in genre_map:
            genre = genre_map[genre]

        if genre in movies:
            return f"Nice choice, I recommend: {random.choice(movies[genre])}"
        else:
            return "Oops! I don't know that genre, Try: Sci-Fi, Romance, Action, Comedy, Horror"

    return "Sorry, I didn't understand that, Can you rephrase?"
print("Chatbot: Hi! Type 'bye' to exit")
while True:
    user = input("You: ")
    response = chatbot(user)
    print("Chatbot:", response)

    if any(word in user.lower() for word in ["bye", "exit", "quit", "goodbye"]):
        break

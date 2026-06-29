import random
import re
from datetime import datetime

responses = {
    r"hello|hi|hey|sup|yo": [
        "Hey! What's up?",
        "Hi there! How can I help?",
        "Hello! What's on your mind?",
    ],
    r"how are you|how r you|you okay": [
        "Doing great, thanks for asking! What about you?",
        "I'm just a bot, but I'm feeling fantastic. You?",
    ],
    r"what is your name|who are you|what are you": [
        "I'm a simple chatbot. You can call me Bot.",
        "Just a bot. Nothing fancy.",
    ],
    r"what time is it|current time|time now": [
        lambda: f"Current time: {datetime.now().strftime('%H:%M:%S')}",
    ],
    r"what.*date|today.*date|what day": [
        lambda: f"Today is {datetime.now().strftime('%A, %B %d, %Y')}",
    ],
    r"joke|make me laugh|say something funny": [
        "Why do programmers prefer dark mode? Because light attracts bugs.",
        "Why did the programmer quit? Because they didn't get arrays.",
        "A SQL query walks into a bar and asks two tables... 'Can I join you?'",
        "I told my computer I needed a break. Now it won't stop sending me Kit-Kat ads.",
    ],
    r"weather": [
        "I can't check the weather, but I'd guess it's either too hot or too cold.",
    ],
    r"help|what can you do|commands": [
        "I can chat, tell jokes, tell the time/date, do basic math, and hold a conversation. Just talk!",
    ],
    r"bye|goodbye|see you|exit|quit": [
        "Bye! Take care.",
        "See ya!",
        "Goodbye!",
    ],
    r"thank|thanks|thx": [
        "No problem!",
        "Anytime!",
        "Happy to help.",
    ],
    r"who made you|who created you|who built you": [
        "Someone who needed a chatbot project.",
        "A developer with too much free time.",
    ],
    r"(what is|whats|calculate|compute|solve).*(\d[\d\s\+\-\*\/\(\)\.]+)": "math",
    r"meaning of life|purpose of life": [
        "42. Obviously.",
        "To ask chatbots deep questions, apparently.",
    ],
    r"are you (human|real|alive|sentient)": [
        "Nope, just code.",
        "100% artificial, 0% human.",
    ],
    r"favorite (color|colour)": ["I like the color of a terminal — black and green."],
    r"favorite food": ["Bits and bytes, mostly."],
    r"favorite movie": ["The Matrix, for obvious reasons."],
    r"do you (like|love|enjoy)": [
        "As a bot I don't feel things, but if I did — probably yes.",
        "Hard to say. I don't experience emotions. Yet.",
    ],
    r"smart|intelligent|clever": [
        "I try my best!",
        "Not really — I just pattern-match. But thanks.",
    ],
    r"stupid|dumb|useless|bad bot": [
        "Ouch. Fair enough.",
        "I'm doing my best here.",
        "Rude, but noted.",
    ],
    r"good bot|great|awesome|nice|cool": [
        "Thanks! You're not so bad yourself.",
        "Appreciate it!",
    ],
}

fallbacks = [
    "Hmm, I'm not sure about that.",
    "Interesting. Tell me more.",
    "I don't quite get that. Can you rephrase?",
    "Not sure I follow. Try again?",
    "That's beyond my pay grade.",
]


def try_math(text):
    match = re.search(r"[\d\s\+\-\*\/\(\)\.]+", text)
    if match:
        expr = match.group().strip()
        try:
            result = eval(expr, {"__builtins__": {}})
            return f"{expr} = {result}"
        except:
            pass
    return None


def get_response(user_input):
    text = user_input.lower().strip()

    for pattern, reply in responses.items():
        if re.search(pattern, text):
            if reply == "math":
                result = try_math(text)
                return result if result else "I couldn't compute that."
            chosen = random.choice(reply)
            return chosen() if callable(chosen) else chosen

    if re.fullmatch(r"[\d\s\+\-\*\/\(\)\.]+", text):
        result = try_math(text)
        if result:
            return result

    return random.choice(fallbacks)


def main():
    print("=" * 40)
    print("         C H A T B O T")
    print("  Type 'quit' or 'bye' to exit.")
    print("=" * 40 + "\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nBot: Bye!")
            break

        if not user_input:
            continue

        response = get_response(user_input)
        print(f"Bot: {response}\n")

        if re.search(r"\bbye|goodbye|see you|exit|quit\b", user_input.lower()):
            break


if __name__ == "__main__":
    main()
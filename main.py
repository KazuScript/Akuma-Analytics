from questions import ask_questions
from logic import calculate_result, get_fruit_result, display_result

def show_welcome():
    print("=" * 50)
    print("🏴‍☠️ WELCOME TO THE PYTHON GAME - AKUMA ANALYTICS 🏴‍☠️")
    print("=" * 50)
    print("\nIn this game, you will answer a series of questions.")
    print("Based on your answers, we will discover which Devil Fruit")
    print("best fits your personality.\n")
    print("There are no right or wrong answers, just be honest!\n")

def start_game():
    input("Press ENTER to start...\n")
    print("Starting game...\n")

def main():
    show_welcome()
    start_game()

    scores = ask_questions()

    category = calculate_result(scores)
    fruit = get_fruit_result(category)

    display_result(fruit)


if __name__ == "__main__":
    main()


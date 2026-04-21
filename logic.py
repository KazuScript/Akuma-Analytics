import random
from fruits import fruits

def calculate_result(scores):
    
    if not scores:
        return None

    # Mayor puntaje
    max_score = max(scores.values())
    
    # Empates
    top_categories = [k for k, v in scores.items() if v == max_score]

    # Si hay empate, elegimos la primera
    result_category = random.choice(top_categories)
    return result_category

def get_fruit_result(category):
    if category in fruits:
        return fruits[category]
    return None


def display_result(fruit):
    if not fruit:
        print("No result could be determined.")
        return

    print("\n" + "=" * 50)
    print(f"{fruit['emoji']} YOUR DEVIL FRUIT RESULT {fruit['emoji']}")
    print("=" * 50)

    print(f"\nName: {fruit['name']}")
    print(f"Type: {fruit['type']}")
    print(f"Rarity: {fruit['rarity']}")
    print(f"\nDescription: {fruit['description']}")
    print(f"\nKnown users: {', '.join(fruit['users_example'])}")
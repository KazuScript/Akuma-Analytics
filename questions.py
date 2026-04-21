questions = [
    {
        "question": "In a difficult situation, what do you rely on the most?",
        "options": {
            "a": ("Raw strength", "strength"),
            "b": ("Strategy and planning", "intelligence"),
            "c": ("Speed and reflexes", "speed"),
            "d": ("Control over others", "control")
        }
    },
    {
        "question": "What kind of power would you prefer?",
        "options": {
            "a": ("Destroy everything", "explosion"),
            "b": ("Protect others", "defense"),
            "c": ("Heal and support", "healing"),
            "d": ("Dominate nature", "nature")
        }
    },
    {
        "question": "How do you face your enemies?",
        "options": {
            "a": ("Head-on combat", "strength"),
            "b": ("Outsmart them", "intelligence"),
            "c": ("Overwhelm with speed", "speed"),
            "d": ("Control the battlefield", "control")
        }
    },
    {
        "question": "What describes you best?",
        "options": {
            "a": ("Aggressive", "explosion"),
            "b": ("Calm and protective", "defense"),
            "c": ("Mysterious", "darkness"),
            "d": ("Free-spirited", "transformation")
        }
    },
    {
        "question": "What would you do with your power?",
        "options": {
            "a": ("Fight strong opponents", "strength"),
            "b": ("Help others survive", "healing"),
            "c": ("Rule or control", "control"),
            "d": ("Explore the world", "transformation")
        }
    }
]

def ask_questions():
    scores = {}

    for q in questions:
        print("\n" + q["question"])

        for key, (text, _) in q["options"].items():
            print(f"{key}) {text}")

        answer = input("Your answer: ").lower()

        if answer in q["options"]:
            category = q["options"][answer][1]
            scores[category] = scores.get(category, 0) + 1
        else:
            print("Invalid answer, skipping...")

    return scores
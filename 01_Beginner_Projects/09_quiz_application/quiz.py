questions = [
    {
        "question": "Which language is used for AI?",
        "options": ["1. Python", "2. HTML", "3. CSS", "4. SQL"],
        "answer": "1"
    },
    {
        "question": "What is the biggest river of India?",
        "options": ["1. Kaveri", "2. Narmada", "3. Godavari", "4. Ganga"],
        "answer": "4"
    },
    {
        "question": "What is the output of 2 + 3?",
        "options": ["1. 4", "2. 5", "3. 6", "4. 7"],
        "answer": "2"
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["1. function", "2. define", "3. def", "4. fun"],
        "answer": "3"
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["1. int", "2. str", "3. float", "4. bool"],
        "answer": "4"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["1. //", "2. #", "3. /*", "4. @"],
        "answer": "2"
    }
]

score = 0

print("__QUIZ APPLICATION__")

for i, q in enumerate(questions):
    print(f"\nQ{i+1}. {q['question']}")

    for option in q["options"]:
        print(option)

    answer = input("Enter your answer (1-4): ")

    if answer == q["answer"]:
        print("Correct answer")
        score += 1
    else:
        print("Wrong Answer")

print("\nQUIZ COMPLETED")
print("Your Score:", score, "/", len(questions))

if score == len(questions):
    print("Excellent! All answers are correct.")

elif score >= 3:
    print("Good job!")

else:
    print("Keep practicing!")

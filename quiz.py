print("WELCOME TO THE QUIZ")
print("WELCOME TO THE QUIZ")

questions = [
    {
        "question": "What is Python?",
        "options": ["A. Programming language", "B. Algorithm", "C. Compiler"],
        "answer": "A"
    },
    {
        "question": "Who developed Python?",
        "options": ["A. Dennis Ritchie", "B. Guido van Rossum", "C. James Gosling"],
        "answer": "B"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["A. //", "B. #", "C. /* */"],
        "answer": "B"
    },
    {
        "question": "Which data type is used to store text?",
        "options": ["A. int", "B. float", "C. str"],
        "answer": "C"
    },
    {
        "question": "What is the correct file extension for Python?",
        "options": ["A. .py", "B. .python", "C. .pt"],
        "answer": "A"
    },
    {
        "question": "Which keyword is used to define a function?",
        "options": ["A. func", "B. def", "C. function"],
        "answer": "B"
    }
]

score = 0

for q in questions:
    print("\n" + q["question"])

    for option in q["options"]:
        print(option)

    user_answer = input("CHOOSE YOUR OPTION (A/B/C): ").upper()

    if user_answer == q["answer"]:
        print("✅ Correct Answer")
        score += 1
    else:
        print("❌ Wrong Answer")

print("\nQuiz Finished")
print("Your Score:", score, "/", len(questions))



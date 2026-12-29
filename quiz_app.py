
questions = [
    {
        "question": "1. Which language is used for AI?",
        "options": ["A. Python", "B. HTML", "C. CSS", "D. SQL"],
        "answer": "A"
    },
    {
        "question": "2. What does CPU stand for?",
        "options": [
            "A. Central Process Unit",
            "B. Central Processing Unit",
            "C. Computer Personal Unit",
            "D. Control Processing Unit"
        ],
        "answer": "B"
    },
    {
        "question": "3. Which is a database language?",
        "options": ["A. CSS", "B. SQL", "C. HTML", "D. XML"],
        "answer": "B"
    },
    {
        "question": "4. Which symbol is used for comments in Python?",
        "options": ["A. //", "B. <!-- -->", "C. #", "D. **"],
        "answer": "C"
    },
    {
        "question": "5. Which company developed Python?",
        "options": [
            "A. Microsoft",
            "B. Google",
            "C. Apple",
            "D. Python Software Foundation community"
        ],
        "answer": "D"
    }
]

score = 0

print("===== PYTHON QUIZ APPLICATION =====")

for q in questions:
    print("\n" + q["question"])

    for option in q["options"]:
        print(option)

    answer = input("Enter your answer (A/B/C/D): ").upper()

    if answer == q["answer"]:
        print("Correct answer!")
        score += 1
    else:
        print("Wrong answer!")

print("\n===== QUIZ RESULT =====")
print("Your Score:", score, "/", len(questions))

if score == 5:
    print("Excellent performance!")
elif score >= 3:
    print("Good job!")
else:
    print("Keep practicing!")

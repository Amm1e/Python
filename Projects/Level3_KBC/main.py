print ("""             Welcome to KBC
this is a small miniature version of KBC.
you would be asked 10 question and the price money progresses as you proceed.
Question1 : 500
Question2 : 5000
Question3 : 50000
Question4 : 500000
Question5 : 5000000
Question6 : 50000000
Question7 : 500000000
Question8 : 5000000000
Question9 : 50000000000
Question10: 500000000000
""")
Question = ["",]
Options = [[]]
Answer = []

kbc_questions = [
    {
        "question": "Which Indian city is famously known as the 'Pink City'?",
        "options": ["A. Udaipur", "B. Jaipur", "C. Jodhpur", "D. Mysuru"],
        "answer": "B. Jaipur",
    },
    {
        "question": "Who wrote the Indian national anthem, 'Jana Gana Mana'?",
        "options": [
            "A. Bankim Chandra Chatterjee",
            "B. Sarojini Naidu",
            "C. Rabindranath Tagore",
            "D. Subhas Chandra Bose",
        ],
        "answer": "C. Rabindranath Tagore",
    },
    {
        "question": "Which planet in our solar system is known as the 'Red Planet'?",
        "options": ["A. Venus", "B. Saturn", "C. Mars", "D. Jupiter"],
        "answer": "C. Mars",
    },
    {
        "question": "In which year did India launch Chandrayaan-3?",
        "options": ["A. 2021", "B. 2022", "C. 2023", "D. 2024"],
        "answer": "C. 2023",
    },
    {
        "question": "Which river is the longest in peninsular India?",
        "options": ["A. Krishna", "B. Narmada", "C. Mahanadi", "D. Godavari"],
        "answer": "D. Godavari",
    },
    {
        "question": "Who was the first woman Governor of an independent Indian state?",
        "options": [
            "A. Vijayalakshmi Pandit",
            "B. Sarojini Naidu",
            "C. Sucheta Kripalani",
            "D. Indira Gandhi",
        ],
        "answer": "B. Sarojini Naidu",
    },
    {
        "question": "Which element has the chemical symbol 'Au'?",
        "options": ["A. Silver", "B. Argon", "C. Gold", "D. Aluminum"],
        "answer": "C. Gold",
    },
    {
        "question": "The Konark Sun Temple is located in which Indian state?",
        "options": ["A. Odisha", "B. Gujarat", "C. Rajasthan", "D. Madhya Pradesh"],
        "answer": "A. Odisha",
    },
    {
        "question": "Which constitutional amendment lowered the voting age in India from 21 to 18?",
        "options": [
            "A. 42nd Amendment",
            "B. 44th Amendment",
            "C. 61st Amendment",
            "D. 73rd Amendment",
        ],
        "answer": "C. 61st Amendment",
    },
    {
        "question": "Who won India's first individual Olympic gold medal?",
        "options": [
            "A. Neeraj Chopra",
            "B. Abhinav Bindra",
            "C. Sushil Kumar",
            "D. Rajyavardhan Singh Rathore",
        ],
        "answer": "B. Abhinav Bindra",
    },
]
counter = 1
money = 0
for question in kbc_questions:

    print (question["question"])
    print (question["options"])
    userAnswer = input("Enter the answer\n").strip().lower()
    full_answer = question["answer"].strip().lower()
    alpha, text = full_answer.split('. ',1)
    if userAnswer in (question["answer"],alpha,text):
        money = money + (50 * 10**counter)
        counter +=1
        print(f"Correct answer you won {money} rupees")
    else:
        print(f"You answered wrong. Thankyou for playing. You won {money} rupees ")
        print(f"the correct answer was {question["answer"]}")
        break



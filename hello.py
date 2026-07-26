import random
name = input("What is your name? ")
print(f"Hello, {name}! would you like to play trivia? (yes or no)")

if input().lower() == "yes":
    print("Great! Lets get started.")
    score = 0
    questions = {
        "What is the capital of France?": "paris",
        "What is 2 + 2?": "4",
        "What is the largest ocean on Earth?": "pacific",
        "What is the chemical symbol for gold?": "au",
        "Who wrote 'Romeo and Juliet'?": "shakespeare"
    }   
    questions_list = list(questions.keys())
    random.shuffle(questions_list)
    for question in questions_list:
        print(question)
        answer = input("Your answer: ").lower()
        if answer == questions[question]:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! The correct answer is {questions[question]}.")
    print(f"Your final score is {score}/{len(questions)}.")
    print(f"thank you for playing, {name}!")
else:
    print("No worries! Maybe next time.")



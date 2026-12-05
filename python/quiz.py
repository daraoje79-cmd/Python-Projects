questions= ("How many classes of food do we have? ",
          "What class of food does rice belong's to? ",
          "Which of the following is an odd number? ",
          "Which animal lays the largest eggs? ",
          "Which of the following is an operating system? ",)


options = (("A. 5", "B. 3", "C. 5", "D. 6"),
           ("A. carbohydrate", "B. protain", "C. Fat and oils", "D. water"),
           ("A. 2", "B. 4", "C. 3", "D. 6"),
           ("A. Chicken", "B. Dog", "C. Ostrich", "D. Whale"),
           ("A. Window", "B. Facebook", "C. GitHub", "D. Iphone"),)

answers = ("D", "A", "C", "C", "A")
guesses = []
score = 0
question_num = 0

for question in questions:
  print ("---------------------------")
  print (question)

  for option in options[question_num]:
    print(option)

  guess = input("What's your answer (A,B,C,D): ").upper()
  guesses.append(guess)

  if guess == answers[question_num]:
    score += 1
    print("Correct")
  else:
    print("Incorrect")
    print(f"The correct answer is {answers[question_num]}")

  question_num += 1

print("---------------------------")
print("         Result            ")
print("---------------------------")

print("Answers: ", end="")
for answer in answers:
  print(answer, end=" ")
print()

print("Guesses: ", end="")
for guess in guesses:
  print(guess, end=" ")
print()

score = int(score / (len(questions)) * 100)
print(f"You score {score}%")




"""
Filename: trivia_game.py
Author: <Zavala, Giselle>
Created: <M911/2025
Instructor: Giselle
"""

score = 0
correct = 0

q1 = input("What is the smallest planet \n").lower()
if q1 == "Mercury":
    score = score + 2
    correct = correct + 1
else:
    if score > 0:
         score = score - 1
print(score, correct)
q2 = input("What is the capital of Korea? \n").lower()
if q2 == "Seoul":
    score = score + 2
    correct = correct + 1
else:
    if score > 0:
        score = score - 1
    print(score, correct)

    q3 = input("What is the color is the sun \n").lower()
if q3 == "yellow":
    score = score + 2
    correct = correct + 1
else:
    if score > 0:
        score = score - 1
print(score, correct)

q4 = input("What is the last planet in the solar system \n").lower()
if q4 == "Neptune":
    score = score + 2
    correct = correct + 1
else:
    if score > 0:
        score = score - 1
print(score, correct)

q5 = input("What planet has life in it: \n").lower()
if q5 == "Earth":
    score = score + 2
    correct = correct +1
    print(score, correct)
else:
    if score > 0:
        score = score - 1

    q6 = input("What is the fastest animal \n").lower()
    if q6 == "Cheetas":
        score = score + 2
        correct = correct + 1
    else:
        if score > 0:
            score = score - 1
    print(score, correct)

    q7 = input("What is the capital of Australia \n").lower()
    if q7 == "Canberra":
        score = score + 2
        correct = correct + 1
    else:
        if score > 0:
            score = score - 1
    print(score, correct)

q8 = input("What is the name of the planet that has rings? \n").lower()
if q8 == "Saturn":
    score = score + 2
    correct = correct + 1
else:
    if score > 0:
         score = score - 1
print(score, correct)

q9 = input("What is the capital of Canada \n")
if q9 == "Ottawa":
    score = score + 2
    correct = correct + 1
else:
    if score > 0:
         score = score - 1
print(score, correct)

q10 = input("What is the national flower of Japan \n")
if q10 == "Cherry Blossom":
    score = score + 2
    correct = correct + 1
else:
    if score > 0:
         score = score - 1
print(score, correct)


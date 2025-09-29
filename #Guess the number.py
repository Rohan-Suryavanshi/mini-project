# #Guess the number
# from random import randint

# easy_level_turns = 10
# hard_level_turns =5
# #function to check user guess against actual answer
# def check_answer(guess,answer):
#     if guess > answer:
#         print("Too High.")
#     elif guess < answer:
#         print("Too Low.")
#     else:
#         print(f"You got it! The answer was {answer}.")
# #make function to set difficluty.

# def set_difficluty():
#     level = input("choose a difficulty.Type 'easy' or 'hard': ")
#     if level == 'easy':
#         return  easy_level_turns 
#     else:
#        return hard_level_turns
    
# def game():
#     #choosing a random number between 1 and 100
#     print("wlcome to the number guessing game")
#     print("I'm thinking of the number between 1 and 100.")
#     answer = randint(1,100)
#     print(f"print the correct answer is{answer}")

#     #choose difficulty
#     turns = set_difficluty()
#     print(f"You have {turns} attempts remeaning to guess the number")

#     #Repeating the guessing function after the answer is wrong
#     guess = 0
#     while guess != answer:

#         #make the user guess the number
#         guess = int(input("make a guess"))

#         check_answer(guess,answer)
# game()

from random import randint
from art import logo

EASY_LEVEL_TURNS = 10
HARD_LEVEL_TURNS = 5

#Function to check user's guess against actual answer.
def check_answer(guess, answer, turns):
  """checks answer against guess. Returns the number of turns remaining."""
  if guess > answer:
    print("Too high.")
    return turns - 1
  elif guess < answer:
    print("Too low.")
    return turns - 1
  else:
    print(f"You got it! The answer was {answer}.")

#Make function to set difficulty.
def set_difficulty():
  level = input("Choose a difficulty. Type 'easy' or 'hard': ")
  if level == "easy":
    return EASY_LEVEL_TURNS
  else:
    return HARD_LEVEL_TURNS

def game():
  print(logo)
  #Choosing a random number between 1 and 100.
  print("Welcome to the Number Guessing Game!")
  print("I'm thinking of a number between 1 and 100.")
  answer = randint(1, 100)
  print(f"Pssst, the correct answer is {answer}") 

  turns = set_difficulty()
  #Repeat the guessing functionality if they get it wrong.
  guess = 0
  while guess != answer:
    print(f"You have {turns} attempts remaining to guess the number.")

    #Let the user guess a number.
    guess = int(input("Make a guess: "))

    #Track the number of turns and reduce by 1 if they get it wrong.
    turns = check_answer(guess, answer, turns)
    if turns == 0:
      print("You've run out of guesses, you lose.")
      return
    elif guess != answer:
      print("Guess again.")


game()


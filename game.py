import random
def play():
  choices=["rock","paper","scissors"]
  user_choice=input("Enter your choice(rock,paper,scissors): ").lower()
  computer_choice=random.choice(choices)
  print(f"User chose: {user_choice}")
  print(f"Computer Chose: {computer_choice}")
  if user_choice==computer_choice:
    print("Its a tie!!!")
  elif user_choice=="rock" and computer_choice=="scissors":
    print("You Win!!!")
  elif user_choice=="paper" and computer_choice=="rock":
    print("You Win!!!")
  elif user_choice=="scissors" and computer_choice=="paper":
    print("You Win!!!")
  elif user_choice in choices:
    print("Computer Wins!!!")
  else:
    print("Invalid input")
play()
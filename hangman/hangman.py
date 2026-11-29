import random
with open("google-10000-english-no-swears.txt","r") as f:
    w=random.choice(f.readlines())
w=w.strip()
n=len(w)
wrong=0
stages = [
    """
  +---+
  |   |
      |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
  |   |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|   |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
=========""",
]
guessed=[]
display="_"
print("Guess the word:"," ".join("_"*n))
while wrong<6 and "_" in display:
    display=[]
    g=input("Enter guess:")
    if g in w:
        print("Correct guess.")
        guessed=guessed+[g]
    elif g in guessed:
        print("Already guessed")
    else:
        print("Wrong guess.")
        guessed=guessed+[g]
        wrong=wrong+1
        print(stages[wrong])
    for letter in w:
        if letter in guessed:
            display.append(letter)
        else:
            display.append("_")
    print(" ".join(display))
    print("Chances left:",6-wrong)    
    if "_" not in display:
        print("="*20)
        print("You win")
        print("="*20)
        break
    if wrong==6:
        print("="*20)
        print("You lost")
        print("="*20)
        break
print("Word is: "+w)
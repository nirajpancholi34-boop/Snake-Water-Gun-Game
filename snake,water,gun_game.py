
# 1  = Snake
# -1 = Water
# 0  = Gun

import random

# Computer randomly selects one choice: Snake, Water, or Gun
computer = random.choice([0, -1, 1])

# Take input from the user
# lower() converts input into lowercase
# strip() removes extra spaces from the beginning and end
youstr = input("Enter your choice : ").lower().strip()

# Dictionary to convert user input into numbers
# s = Snake, w = Water, g = Gun
youDict = {"s": 1, "w": -1, "g": 0}

# Dictionary to convert numbers back into names
reverseDict = {1: "Snake", -1: "Water", 0: "Gun"}

# Check whether the user's input exists in youDict
if youstr not in youDict:
    print("Invalid choice!")

else:
    # Convert the user's choice into its corresponding number
    you = youDict[youstr]

    # Display both the user's and computer's choices
    print("You choose : ", reverseDict[you])
    print("Computer choose : ", reverseDict[computer])

    # If both choices are the same, the result is a draw
    if computer == you:
        print("Its Draw!")

    # Water beats Gun, but Snake beats Water
    # If computer chooses Water and you choose Snake, you win
    elif computer == -1 and you == 1:
        print("You Win!")

    # If computer chooses Water and you choose Gun, you lose
    elif computer == -1 and you == 0:
        print("You Lose!")

    # If computer chooses Snake and you choose Water, you lose
    elif computer == 1 and you == -1:
        print("You Lose!")

    # If computer chooses Snake and you choose Gun, you win
    elif computer == 1 and you == 0:
        print("You Win!")

    # If computer chooses Gun and you choose Water, you win
    elif computer == 0 and you == -1:
        print("You win!")

    # If computer chooses Gun and you choose Snake, you lose
    elif computer == 0 and you == 1:
        print("You lose!")

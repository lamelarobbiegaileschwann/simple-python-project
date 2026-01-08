import random
import time

print("FAST DICE ROLLER SIMULATOR")
print("==========================")

name = input("Enter your name: ")
print("Hi,", name)
print("Rolling the dice fast!\n")

choice = "yes"

while choice == "yes":
    print("Rolling", end="")
    for i in range(3):
        print(".", end="", flush=True)
        time.sleep(0.2)   # faster roll
    print()

    dice = random.randint(1, 6)
    print("You rolled:", dice)

    choice = input("Roll again? (yes/no): ").lower()
    print()

print("Thanks for playing!") 
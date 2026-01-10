import random
import time

def roll_dice():
    """Generates a random number between 1 and 6."""
    return random.randint(1, 6)

def display_dice(value):
    """Prints the ASCII art representation of a die face."""
    # ASCII art for dice faces
    if value == 1:
        print("┌─────────┐")
        print("│         │")
        print("│    ●    │")
        print("│         │")
        print("└─────────┘")
    elif value == 2:
        print("┌─────────┐")
        print("│  ●      │")
        print("│         │")
        print("│      ●  │")
        print("└─────────┘")
    elif value == 3:
        print("┌─────────┐")
        print("│  ●      │")
        print("│    ●    │")
        print("│      ●  │")
        print("└─────────┘")
    elif value == 4:
        print("┌─────────┐")
        print("│  ●   ●  │")
        print("│         │")
        print("│  ●   ●  │")
        print("└─────────┘")
    elif value == 5:
        print("┌─────────┐")
        print("│  ●   ●  │")
        print("│    ●    │")
        print("│  ●   ●  │")
        print("└─────────┘")
    elif value == 6:
        print("┌─────────┐")
        print("│  ●   ●  │")
        print("│  ●   ●  │")
        print("│  ●   ●  │")
        print("└─────────┘")

# Main game loop
print("Welcome to the Dice Rolling Simulator!")
while True:
    user_input = input("Press Enter to roll the dice or 'q' to quit: ").strip().lower()

    if user_input == 'q':
        print("Goodbye!")
        break
    elif user_input == '':
        die1_value = roll_dice()
        die2_value = roll_dice()

        print("\nRolling...")
        time.sleep(1) # Add a small delay for dramatic effect

        print(f"Die 1:")
        display_dice(die1_value)
        print(f"Die 2:")
        display_dice(die2_value)
        print(f"Total: {die1_value + die2_value}\n")
    else:
        print("Invalid input. Press Enter to roll or 'q' to quit.\n")
import random
import time
import os

#game settings
STEP_ODDS = 0.70
STEP_MULTIPLIER = 1.15 
MAX_STEPS = 10           
GOOSE = "🪿"
WATER = "🌊"
DEAD = "💀"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def draw_board(step):
    clear()
    print("Lake Crossing:\n")
    board = [WATER] * MAX_STEPS
    board[step] = GOOSE
    print(" ".join(board))
    print(f"\nStep: {step}/{MAX_STEPS - 1}")

def death_animation():
    clear()
    print("\nThe goose has drowned! 💀\n")
    frames = ["🪿", "🪿", "💦", "💦", "💀"]
    for f in frames:
        clear()
        print(f"\n   {f}")
        time.sleep(0.4)

def main():
    clear()
    print("=== 🪿 Goose Lake Gamble 🪿 ===\n")

    #ask for wager
    while True:
        try:
            wager = float(input("Enter your wager ($): "))
            if wager <= 0:
                raise ValueError
            break
        except ValueError:
            print("Please enter a valid dollar amount.\n")

    multiplier = 1.0
    step = 0

    while True:
        draw_board(step)
        print(f"Current Multiplier: x{multiplier:.2f}")
        print(f"Potential Cashout: ${wager * multiplier:.2f}\n")

        choice = input("Press ENTER to move, or type C to cash out: ").lower()

        if choice == "c":
            clear()
            print("\n💰 You cashed out! 💰")
            print(f"You won: ${wager * multiplier:.2f}\n")
            return

        #attempt to move
        survived = random.random() < STEP_ODDS

        if not survived:
            death_animation()
            print("You lost all your money!\n")
            return

        #increase
        multiplier *= STEP_MULTIPLIER
        step += 1

        #beat the game
        if step == MAX_STEPS:
            clear()
            print("\n🏆 The goose crossed the entire lake! 🏆\n")
            print(f"You win: ${wager * multiplier:.2f}\n")
            return


if __name__ == "__main__":
    main()

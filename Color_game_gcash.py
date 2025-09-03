import random

def display_credits(credits):
    print(f"Gcash Money mo: {credits}")

def get_wager(credits):
    while True:
        try:
            wager = int(input("Magkano tataya mo pang-sugal Ya?: "))
            if wager > 0 and wager <= credits:
                return wager
            else:
                print(f"Invalid wager. Please enter a number between 1 and {credits}.")
        except ValueError:
            print("Dapat Number/Pera yung lalagay mo.")

def get_color_guess():
    while True:
        guess = input("Pili ka ng Kulay (RED, BLUE, WHITE): ").strip().upper()
        if guess in ['RED', 'BLUE', 'WHITE']:
            return guess
        else:
            print("Maling Kulay. Please pumili lang sa RED, BLUE, or WHITE.")

def play_game():
    credits = 1000
    game_active = True
    colors = ['RED', 'BLUE', 'WHITE']

    while game_active:
        display_credits(credits)

        wager = get_wager(credits)
        guess = get_color_guess()

        comp_color = random.choice(colors)
        print("Computer chose:", comp_color)

        if guess == comp_color:
            credits += wager
            print("NANALO KA!")
        else:
            credits -= wager
            print("WHAHAHAHAHA TALO!")

        if credits <= 0:
            print("Ubos na lahat ng Pera Mo ya! tapos na ang laro.")
            break

        continue_game = input("Gusto Mo Pa Bang Maglaro? (Y/N): ").strip().upper()
        if continue_game != 'Y':
            game_active = False

    print(f"Talo kana ya! Ito na pera MO!: {credits}. Salamat sa Paglalaro!")

if __name__ == "__main__":
    play_game()

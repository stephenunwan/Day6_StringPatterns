import string
print("Hey thereeee game player.")
print("There are two games to choose from and they are:\n1. The Pyramid Game\n2. Text Design Game")
start_game = True
while start_game:
    try:
        game_choice = int(input("Please choose 1 or 2: "))
    except ValueError:
        print("Invalid Input. Please choose 1 or 2")
        continue


    if game_choice == 1:
        print("Welcome to the create your pyramid game.")
        while True:
            try:   
                rows = int(input("How many rows do you want the pyramid to be?: "))
                asterisk = "*"
                width = 80
                for i in range (rows):
                    print(asterisk.center(width))
                    asterisk = asterisk + "*" + "*"
                start_game = False
                break
 
            except ValueError:
                print("Invalid input. Please choose a number.")
                continue

    elif game_choice == 2:
        print("Welcome to text based design world.")

        user_choice = input("Input the word you want to design: ").strip().title()
        while True:
            border_symbol = input("Choose a border symbol: ")
            if len(border_symbol) == 1 and border_symbol in string.punctuation:
                break
            else:
                print("Invalid input. Please type a single special character. E.g &, *, @.")
                continue

        symbol_frame = "-"
        top_row = ""
        middle_row = ""
        bottom_row  = ""
        vertical_symbol = "|"
        border = border_symbol
        inside_width = 9
        width = 100
        horizonatl_frame = f"+{(symbol_frame * (inside_width + 2) * len(user_choice)) + (symbol_frame * (len(user_choice)-1))}+"
        for letter in user_choice:
            top_row = top_row + border * (inside_width + 2) + (" " if letter != user_choice[-1] else "")
            middle_row = middle_row + border + f"{letter}".center(inside_width) + border + (" " if letter != user_choice[-1] else "")
            bottom_row = bottom_row + border * (inside_width + 2) + (" " if letter != user_choice[-1] else "")

        top_row = vertical_symbol + top_row + vertical_symbol
        middle_row = vertical_symbol + middle_row + vertical_symbol
        bottom_row = vertical_symbol + bottom_row + vertical_symbol

        print(horizonatl_frame.center(width))
        print(top_row.center(width))
        print(middle_row.center(width))
        print(bottom_row.center(width))
        print(horizonatl_frame.center(width))
        start_game = False


    else:
        print("Invalid input. Please choose 1 or 2")
        continue
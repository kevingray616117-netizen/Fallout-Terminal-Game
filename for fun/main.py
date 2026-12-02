 
# Import the functions and classes needed from our other Python files.
# words.py handles selecting and providing passwords.
# engine.py handles the game state and checking password guesses.
from words import get_words, choose_password
from engine import GameState, check_guess
 
 
# Displays the opening screen of the RobCo terminal.
def display_header():
    # Print a line of 40 equals signs to create a border.
    print("=" * 40)
 
    # Display the terminal title.
    print("       ROBCO INDUSTRIES")
    print("      TERMINAL ACCESS")
 
    # Print another border to finish the header.
    print("=" * 40)
 
 
# Displays all available passwords on the terminal screen.
# words: list[str] means this function expects a list of strings.
def display_words(words: list[str]):
 
    # Display a heading above the available passwords.
    print("\nAVAILABLE PASSWORDS:\n")
 
    # Loop through the password list.
    # range(0, len(words), 3) moves through the list in groups of 3.
    # This allows us to display three passwords on each line.
    for i in range(0, len(words), 3):
 
        # words[i:i + 3] takes up to three passwords from the list.
        # "   ".join() combines them into one line with spaces between.
        print("   ".join(words[i:i + 3]))
 
 
# Main function responsible for running the hacking game.
def play_game():
 
    # Display the RobCo terminal opening screen.
    display_header()
 
    # Ask the player to select a difficulty.
    print("\nSelect difficulty:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")
 
    # A dictionary connects the player's menu selection
    # to the difficulty names used by our words.py file.
    difficulties = {
        "1": "easy",
        "2": "medium",
        "3": "hard"
    }
 
    # Get the player's difficulty selection.
    # strip() removes unnecessary spaces from the input.
    difficulty = input("\nSelection: ").strip()
 
    # Check whether the player entered a valid menu option.
    # If the selection isn't in the dictionary, display an error.
    if difficulty not in difficulties:
        print("Invalid selection.")
 
        # return exits the function and stops the game.
        return
 
    # Get a list of passwords matching the selected difficulty.
    # difficulties[difficulty] retrieves the difficulty name
    # associated with the player's menu selection.
    words = get_words(difficulties[difficulty])
 
    # Randomly select the correct password from the available words.
    password = choose_password(words)
 
    # Create a new GameState object.
    # This tracks information such as attempts remaining,
    # whether the player has won, and whether the game has ended.
    state = GameState(password=password)
 
    # Display the available passwords to the player.
    display_words(words)
 
    # Inform the player that the terminal is locked.
    print("\nTerminal locked.")
    print("Attempts available: 4")
 
    # Keep running the game while it hasn't ended.
    # state.game_over becomes True when the player wins
    # or runs out of attempts.
    while not state.game_over:
 
        # Display how many attempts the player has remaining.
        # The f-string allows us to insert a variable into the text.
        print(
            f"\nAttempts remaining: "
            f"{state.attempts_remaining}"
        )
 
        # Ask the player to enter a password.
        # strip() removes spaces at the beginning and end.
        # upper() converts the guess to uppercase so it matches
        # the format of the available passwords.
        guess = input("Enter password: ").strip().upper()
 
        # Check whether the entered password exists in our word list.
        # If it doesn't, tell the player and ask them to try again.
        if guess not in words:
            print("Invalid password. Try again.")
 
            # continue skips the rest of this loop iteration
            # and returns to the beginning of the while loop.
            continue
 
        # Send the player's guess to engine.py.
        # check_guess() checks the password and updates the game state.
        # The result contains the likeness score if the guess is incorrect.
        result = check_guess(state, guess)
 
        # Check whether the player has successfully guessed the password.
        if state.won:
 
            # Display the successful hacking messages.
            print("\nACCESS GRANTED.")
            print("Terminal successfully hacked.")
 
            # break immediately exits the while loop.
            break
 
        # If a likeness score was returned, display it.
        # None means there is no result to display.
        if result is not None:
            print(f"LIKENESS: {result}")
 
        # Check whether the player has run out of attempts.
        if state.game_over:
 
            # Display the failure message.
            print("\nACCESS DENIED.")
 
            # Reveal the correct password after the game ends.
            print(f"The password was: {password}")
 
 
# This condition checks how the Python file is being executed.
# If this file is being run directly, play_game() will start.
# If another Python file imports this file, the game won't
# automatically start running.
if __name__ == "__main__":
    play_game()
 
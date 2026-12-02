 
# Imports the dataclass decorator, which makes it easier to create
# classes designed to store information.
from dataclasses import dataclass
 
 
# Creates a class to store the current state of the hacking game.
@dataclass
class GameState:
 
    # Stores the correct password that the player needs to guess.
    password: str
 
    # Stores how many incorrect attempts the player has remaining.
    # Starts at 4 by default.
    attempts_remaining: int = 4
 
    # Tracks whether the player has successfully guessed the password.
    # Starts as False because the player has not won yet.
    won: bool = False
 
    # Tracks whether the game has finished.
    # Starts as False because the game is still running.
    game_over: bool = False
 
 
# Creates a function that compares the correct password with the player's guess.
# It returns the number of characters that match in the same positions.
def calculate_likeness(
    password: str,
    guess: str
) -> int:
 
    # zip() compares the two strings character by character.
    # sum() counts how many characters match in the same position.
    #
    # Example:
    # Password: ROBOT
    # Guess:    RAVEN
    # Matches:  R and O = 2
    return sum(
        correct == guessed
        for correct, guessed in zip(password, guess)
    )
 
 
# Creates a function that checks whether the player's guess is valid
# and determines what happens after the guess.
#
# It receives the current game state and the player's guess.
# It returns an integer (likeness score) or None.
def check_guess(
    state: GameState,
    guess: str
) -> int | None:
 
    # If the game has already finished, do not process another guess.
    if state.game_over:
        return None
 
    # Converts the player's guess to uppercase.
    # This means lowercase and uppercase guesses work equally.
    guess = guess.upper()
 
    # Checks whether the guess has the same number of characters
    # as the correct password.
    # If not, the guess is invalid and no attempt is lost.
    if len(guess) != len(state.password):
        return None
 
    # Checks whether the guess contains only alphabetic characters.
    # Numbers, spaces and symbols are not accepted.
    # Invalid guesses do not consume attempts.
    if not guess.isalpha():
        return None
 
    # Checks whether the player's guess matches the password exactly.
    if guess == state.password:
 
        # Changes the player's win status to True.
        state.won = True
 
        # Ends the game because the correct password was found.
        state.game_over = True
 
        # Returns None because no likeness score is needed.
        return None
 
    # If the guess is incorrect, subtracts one from the
    # player's remaining attempts.
    state.attempts_remaining -= 1
 
    # Calls calculate_likeness() to compare the incorrect guess
    # with the correct password.
    # Stores the number of matching characters in likeness.
    likeness = calculate_likeness(
        state.password,
        guess
    )
 
    # Checks whether the player has used their final attempt.
    # If no attempts remain, the game ends.
    if state.attempts_remaining == 0:
        state.game_over = True
 
    # Sends the likeness score back to the part of the program
    # that called this function.
    return likeness
 
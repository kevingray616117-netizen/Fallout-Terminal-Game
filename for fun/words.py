 
import random
 
# Stores the available passwords, separated by difficulty.
# Each difficulty has its own list of possible passwords.
WORD_POOLS = {
    "easy": [
        "ATOM", "VAULT", "WAST",
        "GECK", "NUKE", "RADS"
    ],
    "medium": [
        "ROBOTX", "FUSION", "RANGER",
        "GHOULS", "BUNKER", "REACTR"
    ],
    "hard": [
        "TERMINAL", "WSTELAND",
        "POWERARM", "SCAVENGE",
        "RADIATOR"
    ]
}
 
 
def get_words(difficulty: str) -> list[str]:
    """Return valid passwords for the selected difficulty."""
 
    # Get the password list that matches the chosen difficulty.
    # .lower() ensures that uppercase input is also accepted.
    words = WORD_POOLS.get(difficulty.lower())
 
    # Check whether the selected difficulty exists.
    # If it doesn't, stop the function and raise an error.
    if words is None:
        raise ValueError("Invalid difficulty selected.")
 
    # Get the length of the first word in the selected list.
    # This will be used to check that all passwords are equal in length.
    word_length = len(words[0])
 
    # Create a new list containing only valid passwords.
    # Each word must:
    # 1. Have the same length as the first word.
    # 2. Contain only alphabetical characters.
    # .upper() ensures all passwords use uppercase letters.
    filtered_words = [
        word.upper()
        for word in words
        if len(word) == word_length and word.isalpha()
    ]
 
    # Return the cleaned list of passwords.
    return filtered_words
 
 
def choose_password(words: list[str]) -> str:
    """Randomly select a password."""
 
    # Randomly select and return one password from the supplied list.
    return random.choice(words)
 

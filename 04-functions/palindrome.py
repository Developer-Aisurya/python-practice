"""Check whether a word is a palindrome (reads the same backward)."""

def is_palindrome(word):
    """Return True if the word is a palindrome, ignoring capital letters."""
    word = word.lower()
    # [::-1] reverses the string
    return word == word[::-1]

user_word = input("Enter a word: ").strip()

if is_palindrome(user_word):
    print(f"{user_word} is a palindrome.")
else:
    print(f"{user_word} is not a palindrome.")

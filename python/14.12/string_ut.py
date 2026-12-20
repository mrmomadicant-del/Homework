def to_upper(text):
    return text.upper()

def count_chars(text):
    return len(text)

def is_palindrome(word):
    cleaned = word.lower().replace(" ", "")
    return cleaned[::-1] == cleaned

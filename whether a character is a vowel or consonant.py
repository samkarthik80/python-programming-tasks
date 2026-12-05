def check_char(ch):
    if ch.lower() in "aeiou":
        return "Vowel"
    else:
        return "Consonant"

print(check_char('a'))
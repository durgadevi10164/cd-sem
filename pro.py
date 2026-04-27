def length_of_last_word(s):
    words = s.strip().split()
    return len(words[-1]) if words else 0
text = input("Enter a string: ")
print("Length of last word:", length_of_last_word(text))
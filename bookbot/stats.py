def how_many_words(text):
    words = text.split()
    return len(words)

def how_many_letters(text):
    text = text.lower()

    letters = {}
    for letter in text:
        if letter not in letters:
            letters[letter] = 1
        else:
            letters[letter] += 1
    return letters

def sort_on(letters: tuple[str, int]) -> int:
    return letters[1]

def chars_dict_to_sorted_list(letters: dict[str, int]) -> list[tuple[str, int]]:
    letters_list = []

    for letter in letters:
        letters_list.append((letter, letters[letter]))

    sorted_letters = sorted(letters_list, reverse=True, key=sort_on)
    return sorted_letters

def get_num_words(book_text):
    num_words = len(book_text.split())
    return num_words


def get_chars_dict(book_text):
    chars = {}
    for c in book_text:
        lowered = c.lower()
        if lowered in chars:
            chars[lowered] += 1
        else:
            chars[lowered] = 1
    return chars 


def sort_on(character):
    return character["num"]


def sort_chars(character):
    sorted_list = []

    for char in character:
        new_dict = {"char": char, "num": character[char]}
        sorted_list.append(new_dict)


    sorted_list.sort(reverse=True, key=sort_on)

    return sorted_list


# small test dictionalry of character counts

#test_chars = {
#    "a": 3,
#    "b": 1,
#    "c": 5,
#}

#result = sort_chars(test_chars)
#print(result)


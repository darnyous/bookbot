def get_num_words(text):
    words = text.split()
    return len(words)


def get_char_count(text):
    lower = text.lower()
    chars = list(lower)
    char_dict = {}
    for char in chars:
        if char in char_dict:
            char_dict[char] += 1
        else:
            char_dict[char] = 1
    return char_dict


def sort_on(items):
    return items["num"]


def sorted_char(char_dict):
    sorted_list_of_char_dict = []
    for char in char_dict:
        sorted_dict = {"char": char, "num": char_dict[char]}
        sorted_list_of_char_dict.append(sorted_dict)
    sorted_list_of_char_dict.sort(reverse=True, key=sort_on)
    return sorted_list_of_char_dict

def word_count(text):
    words = text.split()
    return len(words)   

def character_count(text):
    char_count = {}
    for char in text:
        if char.isalpha():  # Consider only alphabetic characters
            char = char.lower()
            if char in char_count:
                char_count[char] += 1
            else:
                char_count[char] = 1
    return char_count

def sorted_dict(d):
    sorted_list = []
    for item in d.keys():
            sorted_list.append({"char": item, "num": d[item]})
    
    sorted_list.sort(key=lambda x: x["num"], reverse=True)

    return sorted_list
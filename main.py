import sys
from stats import word_count, character_count,sorted_dict

def get_book_text(path_to_file):
    with open(path_to_file, 'r', encoding='utf-8') as file:
        return file.read()


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    path = sys.argv[1]
    text = get_book_text(path)
    count = word_count(text)
    caracter_dict = character_count(text)
    sorted_list = sorted_dict(caracter_dict)
    print("============ BOOKBOT ============")
    print(f"Analyzing book foundat {path}")
    print("----------- Word Count ----------")
    print(f"Found {count} total words.")
    print("-------- Character Count --------")
    
    for line in sorted_list:
        print(( f"{line["char"]}: {line["num"]}"))
    print("============= END ===============")      


main()
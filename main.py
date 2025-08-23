import sys
from stats import write_report


def get_book_text(filepath):
    with open(filepath) as f:
        file_txt = f.read()
        return file_txt


def main():
    if len(sys.argv) != 2:
        print('Usage: python3 main.py <path_to_book>')
        sys.exit(1)
    else:
        txt = get_book_text(sys.argv[1])
        print(write_report(txt))
        sys.exit(0)

main()

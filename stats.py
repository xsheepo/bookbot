
def count_words(txt):
    words = txt.split()
    return len(words)


def count_characters(txt):
    chars = {}
    for c in txt.lower():
        if c.isalnum():
            chars[c] = chars.get(c, 0) + 1

    return chars


def write_report(txt):
    words = count_words(txt)
    chars = [(key, value) for key, value in count_characters(txt).items()]
    chars.sort(reverse=True, key=lambda t: t[1])
    msg_1 = f"""
============ BOOKBOT ============
Analyzing book found at books/frankenstein.txt...
----------- Word Count ----------
Found {words} total words
--------- Character Count -------
"""
    word_count_str = [f'{key}: {value}' for key, value in chars]
    msg_2 = '\n'.join(word_count_str)
    msg_3 = '\n============= END ==============='
    return msg_1 + msg_2 + msg_3

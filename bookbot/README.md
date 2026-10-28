# bookbot

BookBot is my first [Boot.dev](https://www.boot.dev) guided project, from the
**Build a BookBot in Python** course.

It reads a plain-text book, counts the words, and tallies how often each letter
appears, then prints a tidy report sorted by frequency.

## Usage

```sh
python3 main.py books/frankenstein.txt
```

No dependencies — Python 3.10+ for the type hints in `stats.py`.

## Sample output

```
============ BOOKBOT ============
Analyzing book found at books/frankenstein.txt
----------- Word Count ----------
Found 75767 total words
--------- Character Count -------
e: 44538
t: 29493
a: 25894
...
============= END ===============
```

## How it works

- `main.py` — argument handling, file reading, and report formatting.
- `stats.py` — `how_many_words`, `how_many_letters` (case-insensitive tally),
  and `chars_dict_to_sorted_list` for the descending sort.
- `books/` — three public-domain Project Gutenberg texts to try it on.

## Notes

The report only prints alphabetic characters; the dictionary still counts
spaces, punctuation, and newlines, which is handy when you want to check a
source file.

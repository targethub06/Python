import time
import sys

# Fix Unicode output on Windows terminal
sys.stdout.reconfigure(encoding="utf-8")

RED = "\033[31m"
RESET = "\033[0m"

with open("music.txt", "r", encoding="utf-8") as file:
    sentence_words = []

    for line in file:
        line = line.strip()

        # Blank line → end of sentence
        if line == "":
            if sentence_words:
                sentence = " ".join(sentence_words)

                for letter in sentence:
                    print(f"{RED}{letter}{RESET}", end="", flush=True)
                    time.sleep(0.3)   # Reduced delay (0.3 too slow)

                print()  # move to next line
                sentence_words = []
        else:
            sentence_words.append(line)

    # Print last sentence if file doesn't end with blank line
    if sentence_words:
        sentence = " ".join(sentence_words)

        for letter in sentence:
            print(f"{RED}{letter}{RESET}", end="", flush=True)
            time.sleep(0.1)

        print()

import sys
import argparse
import os
import random
import re


parser = argparse.ArgumentParser(prog="epsteinator", description="Epsteinify your files")
parser.add_argument("files", nargs="*")
args = parser.parse_args()


PLAIN_TEXT_EXT = [".txt", ".md"]
CODE_TEXT_EXT = [".py", ".js", ".html", ".css", ".java", ".c", ".h", ".cpp", ".hpp", ".bat", ".sh"]

WORD_CHANCE = 0.3
SENTENCE_CHANCE = 0.1


def plain_text(file):
    sentence_pattern = re.compile(r"[^,;.!?]+[,;.!?]\s*")
    sentence_char_pattern = re.compile(r"[a-zA-Z0-9 ]")
    word_pattern = re.compile(r"\w+")

    def word_replacer(match):
        w = match.group()
        if random.random() < WORD_CHANCE: return "■" * len(w)
        return match.group()

    def sentence_replacer(match):
        s = match.group()
        if any(word.isalnum() for word in s.split()) and random.random() < SENTENCE_CHANCE:
            return sentence_char_pattern.sub("■", s[:-1]) + s[-1]
        return word_pattern.sub(word_replacer, s)

    with open(file, "r+", encoding="utf-8") as f:
        content = f.read()
        new_content = re.sub(sentence_pattern, sentence_replacer, content)
        f.seek(0)
        f.write(new_content)
        f.truncate()
    pass


def epsteinify(file):
    name, ext = os.path.splitext(file)
    if ext in PLAIN_TEXT_EXT or ext in CODE_TEXT_EXT:
        plain_text(file)
    pass


def main(argv):
    for file in args.files:
        epsteinify(file)


if __name__ == '__main__':
    main(sys.argv)

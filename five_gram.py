import random
import re
from collections import defaultdict

# load poe.txt

with open("poe.txt", "r", encoding="utf-8") as f:
    text = f.read()

# preprocessing the text into tokens

def preprocess(text):
    text = text.lower()
    text = re.sub(r"[^a-z\s]", "", text)
    return text.split()

tokens = preprocess(text)

models = {n: defaultdict(list) for n in range(1, 6)}

for n in range(1, 6):
    padded = ["<s>"] * (n - 1) + tokens
    for i in range(len(padded) - n + 1):
        context = tuple(padded[i:i+n-1])
        next_word = padded[i+n-1]
        models[n][context].append(next_word)


def generate_text(seed, max_words=40):
    seed_tokens = preprocess(seed)
    output = ["<s>"] * 4 + seed_tokens

    for _ in range(max_words):
        for n in range(5, 0, -1):
            context = tuple(output[-(n-1):])
            if context in models[n]:
                next_word = random.choice(models[n][context])
                output.append(next_word)
                break
        else:
            break

    return " ".join(output[4:])

samples = [
    "the day was about",
    "once upon a time",
    "there was a strange"
]

for i, s in enumerate(samples, 1):
    print(f"\nSample {i}")
    print("Input :", s)
    print("Output:", generate_text(s))

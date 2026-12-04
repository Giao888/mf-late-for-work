"""One line only: the late-for-work excuse — a make.fun entry.

Writes the excuse to entry.txt.
"""
import os

TEXT = 'My bus driver stopped to ask my GPS for emotional support and it rerouted us through his childhood.'

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()

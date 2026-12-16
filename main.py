"""Write the printer's defence line to the kit's output path.

The line is the office printer's own first-person excuse for jamming
five minutes before the big deadline: the jam was not a paper problem,
but a refusal to print placeholder text. Writing the encoded bytes
directly keeps the output identical on every run and platform.
"""

import os

LINE = "I jammed five minutes before the big deadline, not on paper \u2014 on shame. Page 2 said 'Lorem ipsum.' I refuse to be an accomplice."


def main():
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "wb") as f:
        f.write(LINE.encode("utf-8"))

if __name__ == "__main__":
    main()

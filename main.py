import os

LINE = "I jammed five minutes before the big deadline, not on paper \u2014 on shame. Page 2 said 'Lorem ipsum.' I refuse to be an accomplice."

def main():
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

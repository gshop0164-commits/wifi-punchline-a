import os

LINE = "Our Wi-Fi password is 'incorrect' — so every time guests get it wrong, the router helpfully confirms they're right."

def main():
    line = LINE.strip()
    assert line, "entry line must not be empty"
    assert len(line) <= 140, f"entry line is {len(line)} chars, over the 140-char limit"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)

if __name__ == "__main__":
    main()

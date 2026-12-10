import os

LINE = "Our Wi-Fi password is 'incorrect' — so every time guests get it wrong, the router helpfully confirms they're right."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

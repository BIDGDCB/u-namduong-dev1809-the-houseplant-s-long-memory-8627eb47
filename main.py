import os

ENTRY = "Please don't apologize: I dropped four leaves, kept one green toward the door, and learned to tell your footsteps from the ones that never stopped."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()

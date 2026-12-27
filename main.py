import os

ENTRY = "Dearest colleague, please press Cancel if you open the door early — leaving 0:07 glowing makes the next person inherit your countdown."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

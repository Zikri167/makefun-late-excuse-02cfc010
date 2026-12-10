import os

EXCUSE = "Mr. Doyle's peacock courted my Corolla in the driveway for 17 minutes, tail up. I didn't interrupt. It was going well."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()

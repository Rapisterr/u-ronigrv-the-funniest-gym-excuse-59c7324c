"""The Funniest Gym Excuse — entry 1.

Writes the winning one-line excuse (129 chars, within the 1-200 gate)
to /output/entry.txt and prints it.
"""

LINE = "Skipping the gym today because my legs filed a formal complaint after yesterday's stairs, and HR says I have to take the day off."


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

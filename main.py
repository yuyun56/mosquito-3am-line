"""Write the mosquito's one line for the 3 a.m. bite.

The line names all three required details concretely: the exact time
(3:07 a.m.), the place in the room (behind the laundry chair) and the
bite spot (the mole on the left ankle), then lands the punchline on
the fan, all inside the 100-character gate.
"""

import os

LINE = (
    "3:07 a.m., behind your laundry chair: I bit the mole on your "
    "left ankle, then framed the fan."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

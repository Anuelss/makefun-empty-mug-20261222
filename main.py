"""Write one text message from an empty desk mug at 3 PM.

The program writes a single line, at most 160 characters, to
/output/entry.txt. It uses only the Python standard library.
"""

import os

TEXT = (
    "3 PM, I'm empty down to the sad brown ring, and you just waved "
    "at the security camera. Refill me before you apologize to the plants."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(TEXT) <= 160:
        raise ValueError("The mug text must be between 1 and 160 characters.")
    if "\n" in TEXT or "\r" in TEXT:
        raise ValueError("The mug text must be a single line.")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT + "\n")

    # Read the file back so a silent write problem cannot pass unnoticed.
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        written = handle.read()
    if written != TEXT + "\n":
        raise ValueError("The written entry does not match the mug text.")

    print(TEXT)
    print(f"Wrote {len(TEXT)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

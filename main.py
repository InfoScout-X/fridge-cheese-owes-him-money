"""What Your Smart Fridge Judges You For at 2 AM

Gate: /output/entry.txt, UTF-8, 1-180 characters.
Revised: timestamp first for group-chat timing, empty-handed for the image.
"""

import os

ENTRY = "2 AM update: fourth visit tonight; he stared at the cheese, whispered 'we meet again,' and left empty-handed — either dieting, or the cheese owes him money."


def main() -> None:
    assert 1 <= len(ENTRY) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Design notes — the smart fridge reports to the group chat.
# The scene is specific: fourth opening, 2 AM, nothing taken.
# That last detail is the joke's engine — a fridge can forgive
# a snack, but a man who opens the door, stares, whispers to
# the cheese and leaves empty-handed is conducting some kind
# of negotiation the appliance cannot approve. The fridge
# speaks like a concerned relative filing a report, which is
# why the line opens as an update rather than an accusation.
# The closing either/or gives two explanations, one charitable
# and one absurd, and the absurd one wins by being last.
# Family-friendly throughout: the crime is cheese-related
# suspense, and the only victim is the man's dignity.

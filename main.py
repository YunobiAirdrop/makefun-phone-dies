"""Write the one-line joke entry to /output/entry.txt (stdlib only)."""
import os

# Revised after candidate review: the truncated goodbye text itself (brief's
# "one letter per second") causing a countable family escalation beat the
# autocorrect gag — more lived-in panic, stronger surprise turn.
LINE = (
    "At 1%, your 'call m—' reached Mom at 11:48, then I died; by 12:03 "
    "she'd called 6 cousins, 2 neighbours, and a priest. I woke up grounded."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

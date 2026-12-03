import os
import sys


def main():
    line = "Tired of watching the sunrise from behind blackout curtains? One dab and brunch is back on the menu \u2014 yours, not you."
    # Fail loudly instead of submitting an entry the gate would refuse:
    # the gate wants UTF-8 text of 1 to 199 characters, not only whitespace.
    if not line.strip():
        sys.exit("entry is blank")
    if len(line) > 199:
        sys.exit("entry is %d characters, over the 199 limit" % len(line))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

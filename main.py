import os
import sys

ENTRY = "I am the only one in this house who kept their New Year's resolution, and it was to wake you at 5."

def main():
    if len(sys.argv) > 2 and sys.argv[2]:
        if sys.argv[2].endswith(".txt"):
            out_path = sys.argv[2]
        else:
            out_path = os.path.join(sys.argv[2], "entry.txt")
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        out_path = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    elif os.environ.get("OUTPUT_PATH"):
        out_path = os.environ["OUTPUT_PATH"]
    else:
        out_path = "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    text = ENTRY.rstrip() + ("" if ENTRY.rstrip().endswith(".") else ".")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

if __name__ == "__main__":
    main()

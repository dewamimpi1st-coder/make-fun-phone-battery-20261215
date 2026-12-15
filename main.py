import os

CLAUSES = [
    "I'm at 3%.",
    "You followed the shelf tutorial, pocketed the leftover screw, and called the wobble 'character.'",
]


def build_entry():
    entry = ""
    for clause in CLAUSES:
        if entry:
            entry = entry + " " + clause
        else:
            entry = clause
    return entry


def write_entry(entry):
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")


def main():
    entry = build_entry()
    write_entry(entry)
    print(entry)


if __name__ == "__main__":
    main()

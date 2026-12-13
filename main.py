# houseplant-memory-1: the note a neglected plant leaves behind.
# Courtesy opens the line and does the accusing: a thank-you for
# Tuesday's water, dated against the long dry stretch since
# August 3rd. Keeping the dead leaf is the plant's one act of
# bookkeeping, and the closer hands the memory back to the owner.
# Deterministic, standard library only, one line to the output file.
# Revised after a local run: the em dash is written as an escape
# so the source stays plain ASCII while the output keeps it.

import os

LINE = (
    "Thank you for the water on Tuesday \u2014 my first since "
    "August 3rd. I've kept the leaf that died waiting, so neither "
    "of us has to rely on your memory."
)


def write_entry():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    write_entry()

"""Cat's Out-of-Office: one-line cat auto-reply entry.

Revision 4 of five finalists from a 24-candidate pool, ranked by a
dual-judge tournament; the champion is committed last. Writes the
line to entry.txt under MAKEFUN_OUTPUT_DIR (default /output)
and prints it.
"""

import os

LINE = (
    "My human left for vacation on Friday; since then I have "
    "held 9 meetings with the window birds and approved none "
    "of your requests."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

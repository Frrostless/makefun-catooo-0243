"""Cat's Out-of-Office: one-line cat auto-reply entry.

Revision 2 of five finalists from a 24-candidate pool, ranked by a
dual-judge tournament; the champion is committed last. Writes the
line to entry.txt under MAKEFUN_OUTPUT_DIR (default /output)
and prints it.
"""

import os

LINE = (
    "Out of office: the human returns Sunday, at which point I "
    "will pretend I never noticed he was gone and demand "
    "dinner twice."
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

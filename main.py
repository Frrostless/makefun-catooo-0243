"""Cat's Out-of-Office: one-line cat auto-reply entry.

Revision 1 of five finalists from a 24-candidate pool, ranked by a
dual-judge tournament; the champion is committed last. Writes the
line to entry.txt under MAKEFUN_OUTPUT_DIR (default /output)
and prints it.
"""

import os

LINE = (
    "I am out of office until Monday; if you are the neighbor "
    "with the spare key, the litter box situation is exactly "
    "as urgent as it smells."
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

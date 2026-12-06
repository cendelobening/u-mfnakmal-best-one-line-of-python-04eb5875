"""Write our one-line Python entry (Easter Computus) to /output/entry.txt.

Pure stdlib. The entry itself is a single line of Python: it computes the
date of Easter Sunday for the current year with the anonymous Gregorian
Computus algorithm and prints it as a full date. No other file is written.
"""

import os
import stat

# The entry: one line of Python, 1-500 chars, valid and runnable as written.
# The Computus steps keep their classic single-letter names; the result is
# folded into one day-number `n` and handed to datetime.date, which formats
# itself -- no month-name table needed.
LINE = """import datetime;y=datetime.date.today().year;a=y%19;b=y//100;c=y%100;d=b//4;e=b%4;f=(b+8)//25;g=(b-f+1)//3;h=(19*a+b-d-g+15)%30;i=c//4;k=c%4;l=(32+2*e+2*i-h-k)%7;m=(a+11*h+22*l)//451;n=h+l-7*m+114;print(f"Easter {y} falls on {datetime.date(y,n//31,n%31+1):%A, %d %B %Y}")"""

OUTPUT = "/output/entry.txt"


def main():
    if not 1 <= len(LINE) <= 500:
        raise SystemExit(f"entry line is {len(LINE)} chars, must be 1-500")
    # The line must be valid Python that runs as written; prove it before
    # writing anything.
    compile(LINE, "<entry>", "exec")
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUTPUT, 0o644)
    # Read it back and verify exactly what landed on disk.
    with open(OUTPUT, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit("entry.txt on disk does not match the entry line")
    mode = stat.S_IMODE(os.stat(OUTPUT).st_mode)
    if mode != 0o644:
        raise SystemExit(f"entry.txt mode is {oct(mode)}, expected 0o644")
    print(f"wrote {len(LINE)} chars to {OUTPUT} (mode 0644, verified)")
    print(LINE)


if __name__ == "__main__":
    main()

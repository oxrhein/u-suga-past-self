"""Two Lines to Your Past Self - make.fun entry.

Writes a two-line warning to one's past self to entry.txt:
line 1 warns about one specific moment in a single sentence,
line 2 says in one sentence why that moment mattered.
Total 198 characters; the gate (RULES.txt) allows 1-280.
Stdlib only, no network, deterministic.
"""

import os

# Two lines, 198 characters including the newline.
LINE_1 = "Don't hang up on your mother when she calls at midnight to tell you your father is in the hospital."
LINE_2 = "You will spend the next ten years wishing you had stayed on the line for those last three minutes."

ENTRY = LINE_1 + "\n" + LINE_2


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

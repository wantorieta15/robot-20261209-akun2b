"""Funniest "I'm Not a Robot" Proof Wins -- Akun 2 (reviser).

A one-sentence proof of humanity: I fail the CAPTCHA eleven times,
cry into cold nuggets at 2:47 AM, and the toaster talks back --
then admits it failed its own test too.
137 characters, 25 words, one sentence -- inside the kit gate
(1-250 characters, at most 25 words, single sentence).
Stdlib only; writes entry.txt directly, no atomic write.
"""

import os

ENTRY = "I failed the traffic-light test 11 times, cried into 3 cold nuggets at 2:47 AM, and my toaster whispered back, 'Same, bro, I failed too.'"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(entry_path, 0o644)
    print("wrote %s (%d characters)" % (entry_path, len(ENTRY)))


if __name__ == "__main__":
    main()

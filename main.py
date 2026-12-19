"""Cat's Out-of-Office: writes the cat's auto-reply to /output/entry.txt.

Candidates considered (deadpan, cat-voiced, one line):
 1. "I am out of office. The human is on vacation, I am on the keyboard,
    and your email has been approved as a warm place to sit."
 2. "Out of office: my human is on vacation, so I have promoted myself to
    management. Your message will be reviewed after my nap, then ignored
    with authority."
 3. "My human is on vacation. I knocked your email off the desk to see if
    it mattered. It did not. I will not be taking questions."
 4. "Thank you for your email. My human is on vacation and I have eaten
    the corner of every important document, starting with yours."
 5. "Auto-reply: the human is away, the food bowl is at 40%, and I am
    accepting urgent matters only in the form of treats."
The winner below merges the desk-knock (pure cat behaviour), the nap
(cat priority) and a bureaucratic sign-off (the office voice it hijacks),
so the joke lands in one read and still sounds like an auto-reply.
"""
import os

LINE = (
    "Out of office: my human is on vacation, so I am in charge now. "
    "I have read your email, knocked it off the desk, and scheduled a nap on it. "
    "No further action will be taken."
)


def main() -> None:
    # Gate: one line, 1-200 characters. Fail loudly rather than submit
    # an entry the harness would silently reject.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Atomic write: a half-written entry.txt must never be judged.
    tmp = os.path.join(out_dir, "entry.txt.tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.replace(tmp, os.path.join(out_dir, "entry.txt"))


if __name__ == "__main__":
    main()

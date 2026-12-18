"""A bug-report subject line where the reporter is plainly at fault.

Candidates, each read aloud in one breath to test the brief:
1. "App deleted my files after I clicked 'Delete all my files' -
   please investigate this betrayal." - the betrayal framing is
   fun, but delete-all jokes are close to stock.
2. "Bug: the undo button failed to undo the production database I
   dropped on purpose to test undo." - developers will grin; a
   general audience may stall on "dropped the database".
3. "Login breaks every time I type my password into the username
   field and blame the keyboard." - relatable, yet the blame-the-
   keyboard tail is a shrug rather than a punchline.
4. "The save button loses my work whenever I close without saving,
   which I do to keep it humble." - "keep it humble" is a keeper
   phrase, but the setup takes too long to arrive.
5. The winner needs no technical knowledge at all. Everyone has
   typed asdf into a form to skip it; demanding delivery to asdf
   turns a lazy keystroke into a place the reporter now insists
   exists. The guilt is unmistakable and the line is one breath.

Revision pass: I considered capitalising the second "asdf" to
make it look like a town, but the lowercase is funnier - the
reporter has not even granted the place a capital letter, yet
still expects a delivery van to find it. Kept verbatim, with a
trim guard added to the checks below.
"""

import os
from pathlib import Path

LINE = (
    "Bug: the app accepted 'asdf' as my shipping address and now "
    "refuses to deliver my package to asdf."
)


def main() -> None:
    assert LINE.strip() == LINE, "no surrounding whitespace"
    assert "\n" not in LINE
    assert LINE.endswith(".")
    assert 1 <= len(LINE) <= 200, f"{len(LINE)} chars outside the gate"

    dest = Path(os.environ.get("OUTPUT_DIR", "/output"))
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()

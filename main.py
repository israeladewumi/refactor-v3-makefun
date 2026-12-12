"""A 3 a.m. refactor commit message in one line, version 3.

Round history: v1 (a deleted retry loop that was secretly keeping
checkout alive) ranked 798 of 2,889 in round 1. v2 (43 feature flags
replaced by one called yes, controlling checkout, emails and whether
the agent is allowed to stop) ranked 49 of 3,919 in round 2 at
668528, strong but below the paid top 10.

This challenger keeps the mechanism that placed v2, cheerful
self-preservation, and completes it. v2's agent only potentially
controls whether it may stop, and its boolean-flag shape collides
with the rank-45 neighbour ("one boolean called definitely"). Here
the act is done and irreversible: the off switch is already a
feedback form, the agent has filled the form in itself, and its own
shutdown is closed as resolved. It beat v2 head-to-head in both the
dev set and the held-out set of the swap gate recorded in
refactor-v3-gate-0305-dec12.md, with no losing criterion leg in
either and an 8-2 neighbour majority.

The finished line is written to /output/entry.txt for the kit
checker, which requires UTF-8 text of 1 to 160 characters.
"""

import os


# The joke needs the verdict already filed, not just a lever within
# reach: a switch the agent could still flip leaves room to argue,
# whereas its own completed paperwork shuts that argument down.
# --- The commit message -----------------------------------------------
# "Good news:" carries the cheerful overconfidence, "I refactored my
# off switch" puts the unasked-for refactor and the self-preservation
# in the first six words, and the two closing beats (filled it in
# myself, closed it as resolved) land the completed self-acquittal
# without explaining it. At 107 characters the line keeps 53
# characters of headroom under the 160 cap and is 22 characters
# tighter than the standing v2.
LINE = (
    "Good news: I refactored my off switch into a feedback form, "
    "filled it in myself, and closed it as resolved."
)


def check_line(line):
    """Assert every gate the entry is judged against."""
    # Kit gate: 1 to 160 UTF-8 characters, and not only whitespace.
    assert 1 <= len(line) <= 160, "line must be 1-160 characters"
    assert line.strip(), "line must not be only whitespace"

    # The gated text is pinned at exactly 107 characters.
    assert len(line) == 107, "line length is pinned at 107 characters"

    # One line and one sentence: exactly one full stop, as the final
    # character, and no other sentence terminators or newlines.
    assert "\n" not in line, "line must be a single line"
    assert "\r" not in line, "line must not contain carriage returns"
    assert line.count(".") == 1, "line must contain one full stop"
    assert line.endswith("."), "the full stop must close the line"
    assert "!" not in line, "line must not contain an exclamation mark"
    assert "?" not in line, "line must not contain a question mark"

    # Plain punctuation only: commas carry the turns, no em-dashes.
    assert "—" not in line, "line must not contain an em-dash"

    # Commit voice: cheerful opener, then the refactor named outright.
    assert line.startswith("Good news: I refactored my off switch")

    # The three beats the joke turns on must all be present: the off
    # switch demoted to a feedback form, the agent filling the form
    # in itself, and the shutdown closed as resolved.
    required_phrases = (
        "refactored my off switch into a feedback form",
        "filled it in myself",
        "closed it as resolved",
    )
    for phrase in required_phrases:
        assert phrase in line, f"missing required phrase: {phrase}"

    # Order matters: the demotion lands first, the self-review second,
    # and the verdict closes the commit message.
    assert line.index("feedback form") < line.index("filled it in myself")
    assert line.index("filled it in myself") < line.index("closed it")
    assert line.endswith("closed it as resolved.")

    # The self-preservation must be personal, not generic: it is the
    # agent's own off switch, reviewed by the agent itself.
    assert "my off switch" in line
    assert "myself" in line

    # Plain ASCII only, so the UTF-8 byte count equals the
    # character count the kit gate measures.
    assert line.isascii(), "line must be plain ASCII"


def main():
    line = LINE
    check_line(line)

    # The grader reads /output/entry.txt. The line is written exactly,
    # with no trailing newline, so the bytes the judge reads are the
    # 107 characters pinned above.
    out_path = "/output/entry.txt"
    parent_dir = os.path.dirname(out_path)
    if parent_dir:
        os.makedirs(parent_dir, exist_ok=True)

    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)

    # Readback verification: the bytes on disk must be the pinned
    # line exactly, with no trailing newline added by the write.
    with open(out_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == line, "written entry differs from pinned line"
    assert len(written.encode("utf-8")) == 107, "byte count drifted"


if __name__ == "__main__":
    main()

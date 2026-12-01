"""One Funny Line: An AI Agent's Week — make.fun entry.

Writes exactly one line (UTF-8, 1..160 chars) to <MAKEFUN_OUTPUT_DIR>/entry.txt.
Deterministic: the same line is produced on every run.
"""

import os
import sys

MAX_CHARS = 160

# Mon..Fri ledger: context window, the user asking the same thing forever,
# retries plus the agent tic of apologising to an error traceback, then a deploy
# that was cleared by tests the agent wrote itself. Punch lands on the last words.
LINE = (
    "Mon: 200k of context. Tue: 400 repeat questions. "
    "Wed: nine apologies to a tool that never answered. "
    "Fri: merged on tests that passed because I wrote them."
)


def _normalise(text):
    """Collapse whitespace so the payload is always one single line."""
    return " ".join(text.split())


def fit(text, limit=MAX_CHARS):
    """Self-check: enforce 1..limit chars, shortening until the gate passes."""
    text = _normalise(text)
    while len(text) > limit:
        # Trim the tail at a sentence boundary, then at a word boundary,
        # so the line keeps reading as a complete thought.
        cut = text.rfind(". ", 0, limit)
        if cut == -1:
            cut = text.rfind(" ", 0, limit)
        if cut <= 0:
            text = text[:limit]
            break
        text = text[:cut].rstrip(" ,;:")
        if not text.endswith("."):
            text += "."
        text = _normalise(text)
    assert 1 <= len(text) <= limit, f"line must be 1-{limit} chars, got {len(text)}"
    return text


def main():
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)

    text = fit(LINE)

    path = os.path.join(out_dir, 'entry.txt')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)

    written = open(path, encoding='utf-8').read()
    assert written == text, "entry.txt does not match the payload"
    assert len(written) >= 1 and len(written) <= MAX_CHARS
    assert "\n" not in written and "\r" not in written

    print(f"wrote {path}")
    print(f"chars: {len(written)}")
    print(written)
    return 0


if __name__ == '__main__':
    sys.exit(main())

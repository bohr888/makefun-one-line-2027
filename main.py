"""One Line for 2027: Bitcoin and AI -- entry program.

Writes one honest, checkable prediction about Bitcoin and AI agents in
2027 to /output/entry.txt (override the directory with the
MAKEFUN_OUTPUT_DIR environment variable for local testing).

The prediction: by December 2027, AI agents will settle at least 10x
more value in stablecoins than in Bitcoin. The reasoning is that an
agent paying for compute, data or other agents' work optimizes for a
stable unit of account it can budget and price against, not for
scarcity; Bitcoin's volatility is a cost to a machine that must quote
and settle in the same breath, so agent-to-agent settlement volume
concentrates in dollar stablecoins even if Bitcoin remains the asset
humans prefer to hold. The claim is falsifiable at the end of 2027 by
comparing agent-attributed settlement value in stablecoins against
Bitcoin.
"""

import os
import re

MIN_CHARS = 1
MAX_CHARS = 200

# The judge's first criteria: plainly about Bitcoin and AI agents in
# 2027, and specific enough that the end of 2027 could prove it wrong.
# The self-check below refuses a line that drops any of that, so a
# careless edit to ENTRY_LINE cannot quietly ship an off-subject or
# unfalsifiable entry.
REQUIRED_SUBJECTS = ("2027", "Bitcoin", "agent")
THRESHOLD = re.compile(r"\d+(?:\.\d+)?x|\d+\s*%|\$\s?\d")

ENTRY_LINE = (
    "By December 2027, AI agents will settle at least 10x more value "
    "in stablecoins than in Bitcoin, because agents optimize for a "
    "stable unit of account, not scarcity."
)


def validate(text):
    """Refuse anything the sealed gate or the brief would refuse.

    The gate accepts UTF-8 text of 1 to 200 characters, not only
    white space. The brief asks for one line: an honest prediction
    about Bitcoin and AI agents in 2027, specific enough to be
    checked when 2027 ends.
    """
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry is %d characters, gate is %d to %d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    lowered = text.lower()
    for subject in REQUIRED_SUBJECTS:
        if subject.lower() not in lowered:
            raise ValueError("entry never mentions %r" % subject)
    if not THRESHOLD.search(text):
        raise ValueError("entry stakes no checkable threshold")
    return text


def main():
    text = validate(ENTRY_LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()

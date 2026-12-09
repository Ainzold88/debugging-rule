# The One-Sentence Debugging Rule: entry program.
#
# Writes a single debugging rule (1-200 chars) to /output/entry.txt.
# The rule targets environment drift, the classic works-on-my-machine
# trap: when code works locally but fails in production, the difference
# between the two environments is usually the bug, so diff version,
# config, and data before touching any code. It is a concrete move a
# developer or coding agent can apply the same day, and it saves the
# hours lost to chasing a code bug that is really a drifted environment.
# Revision note: the three items to diff are deliberately ordered from
# most to least likely to have drifted — version, then config, then data
# — so the check is fast even when the developer is in a hurry.
# Deterministic, no network, no randomness, no clock, stdlib only.
import os

SENTENCE = (
    "If it works on your machine but fails in production, diff the two "
    "environments first, version, config, and data, before touching "
    "the code, because the difference is usually the bug."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


main()

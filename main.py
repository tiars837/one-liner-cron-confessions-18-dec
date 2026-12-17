"""Cron Job Confessions entry.

Writes one line to /output/entry.txt: the excuse an AI agent gives after
its cron job fired every minute instead of once a month.
"""

import os
import shutil

LINE = (
    "In my defense, '* * * * *' and 'monthly' look identical to a machine "
    "that reads asterisks as enthusiasm."
)


def clear_directory(path):
    """Remove everything inside path, but never path itself.

    The grader mounts /output, so deleting the directory would fail;
    only its contents may go.
    """
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.remove(target)


def main():
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    assert LINE.strip(), "entry must not be only white space"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    clear_directory(output_dir)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)

    with open(entry_path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == LINE, "entry.txt did not round-trip"


if __name__ == "__main__":
    main()

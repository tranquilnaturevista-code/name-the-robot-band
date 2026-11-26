"""Name the Robot Band — entry program.

Writes one fixed line to ``/output/entry.txt`` (or the directory named
by ``$MAKEFUN_OUTPUT_DIR`` / ``$OUTPUT_DIR``): the name of a band made
of robots, plus a few words about its hit song.

The line: a robot vacuum band called The Roombas, whose hit single is
"Suck It Up". The joke works twice — first the band name itself (a
vacuum cleaner as a rock band), then the hit-song line, where "number
one for twelve weeks" collapses into the most Roomba fate imaginable:
every one of those weeks spent wedged under the couch. No setup is
explained; the punchline is the last clause, and it lands on the first
read.

The program is fully deterministic: the same line on every run, no
randomness, no network, no files read. Before writing it checks the
line against the competition gate (1–200 characters, one line, not
only whitespace, no control characters) and refuses to write if the
gate fails. It writes through a temporary file in the same directory
and renames it into place, so a crash can never leave a half-written
entry, then reads the file back and checks the gate again on what is
actually on disk. The output file is world-readable (mode 0644)
because the scorer reads it as another user.
"""

import os
import sys
import tempfile

ENTRY = (
    "The Roombas \u2014 hit single 'Suck It Up' spent twelve weeks at "
    "number one, all of them stuck under the couch."
)

MIN_LEN = 1
MAX_LEN = 200


def gate_errors(text):
    """Return a list of gate violations for `text` (empty = passes)."""
    errors = []
    if not text.strip():
        errors.append("entry is empty or only whitespace")
    if not MIN_LEN <= len(text) <= MAX_LEN:
        errors.append(
            "entry is %d characters long, gate allows %d-%d"
            % (len(text), MIN_LEN, MAX_LEN)
        )
    if "\n" in text or "\r" in text:
        errors.append("entry must be a single line")
    stray = sorted(
        c for c in text
        if (ord(c) < 0x20 or ord(c) == 0x7F) and c not in "\n\r"
    )
    if stray:
        errors.append(
            "entry holds control characters: %s"
            % ", ".join("U+%04X" % ord(c) for c in stray)
        )
    return errors


def output_dir():
    """Where entry.txt goes: MAKEFUN_OUTPUT_DIR, OUTPUT_DIR, /output."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def write_atomically(path, text):
    """Write `text` to `path` via temp file + rename, mode 0644."""
    folder = os.path.dirname(path) or "."
    fd, tmp = tempfile.mkstemp(dir=folder, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(text)
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
        os.chmod(path, 0o644)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def main():
    errors = gate_errors(ENTRY)
    if errors:
        for error in errors:
            print("gate failed: %s" % error, file=sys.stderr)
        return 1
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    write_atomically(path, ENTRY)
    with open(path, encoding="utf-8") as handle:
        on_disk = handle.read()
    errors = gate_errors(on_disk)
    if errors or on_disk != ENTRY:
        for error in errors:
            print("verify failed: %s" % error, file=sys.stderr)
        if on_disk != ENTRY:
            print("verify failed: disk content differs from ENTRY",
                  file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (len(on_disk), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())

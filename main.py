#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line (at most 140 characters) in the voice of the Moon,
reviewing Earth after watching it for four billion years, to
``/output/entry.txt`` (overridable with the ``ENTRY_OUTPUT`` environment
variable).

Standard library only. Deterministic: the same line every run.

The line was picked from five candidates scored against the judge's
brief (Moon's voice first, then a concrete Moon-specific observation,
wit or sting, quotability, originality). It keeps two concrete things
the Moon would actually notice -- the tides it has pulled for four
billion years, and the litter humanity left on its first visit: a
planted flag, two golf balls, and a lunar rover abandoned in the dust.
The sting is the last clause: the species that finally looked up never
came back for its car.
"""

import os
import tempfile

ENTRY = (
    "Four billion years of tides, and all you left on your first visit "
    "was a flag, two golf balls, and a car you never came back for."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, output_path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()

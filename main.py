"""One line, delivered at contract speed.

This module writes a single excuse — at most 160 characters, as the
bounty brief demands — spoken by the coffee machine itself, in its own
voice, for why Monday morning moves the way it does around here.

The machine is not broken, and it is certainly not sorry. It is working
to rule. Under the terms it negotiated, Monday labour is strictly
itemised: one drip, one sigh, one glance at the clock, and nothing
beyond what the agreement spells out. Any grievance about the pace of
service is a union matter, and union matters go through the proper
channel — the toaster, who serves as shop rep and takes all complaints
so the machine doesn't have to.

Running the module writes that excuse, unchanged and exactly as worded,
to ``entry.txt`` in the output directory. No overtime, no extras, no
trailing newline. Management has been notified.
"""

import os

ENTRY = (
    "Per my union contract, Mondays I work to rule: one drip, one sigh, "
    "one glance at the clock. File complaints with the toaster, he's my rep."
)


def output_path():
    """Resolve where entry.txt belongs, per the agreed terms.

    The bounty runner points MAKEFUN_OUTPUT_DIR at its collection
    directory; when nobody has said otherwise, /output is the standing
    arrangement. Either way the filename itself is non-negotiable.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def local_fallback_path():
    """The break-room alternative: an output/ folder beside this file.

    Only used when the contracted directory can't be written to — the
    machine will still produce its one line, just closer to home.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output", "entry.txt")


def write_entry(path):
    """Write the excuse exactly as worded — no garnish, no newline."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


def main():
    # Contract check before any work begins: the excuse must stay a
    # single line of exactly 138 characters, with no trailing newline
    # sneaking in as unpaid overtime.
    assert len(ENTRY) == 138, f"entry must be 138 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY and not ENTRY.endswith("\n"), "entry must be one line"

    try:
        write_entry(output_path())
    except OSError:
        # The contracted directory refused the delivery, so the line
        # is filed locally instead — same words, same length, no fuss.
        write_entry(local_fallback_path())


if __name__ == "__main__":
    main()

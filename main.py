#!/usr/bin/env python3
"""The 2 AM Fridge Excuse: one line from a smart fridge with no snacks left.

Pure standard library, deterministic, offline. The variant is chosen with
the FRIDGE_EXCUSE_VARIANT environment variable (1-6, with ENTRY_VARIANT
accepted as a fallback name); a missing, unparsable, or out-of-range value
simply selects the default. Variant 1 is that default because it came out
ahead of every other candidate when they were compared head-to-head in both
presentation orders, so an unset environment still ships the strongest line.
The chosen line is written to /output/entry.txt, falling back to
entry.txt in the current working directory when /output is not writable.
"""

import os

LINES = {
    1: "I deleted footage of midnight-you raiding me; loyalty's my last feature.",
    2: "I sent three low-snack alerts; you snoozed them like destiny.",
    3: "Only condiments survived, and they're not speaking to either of us.",
    4: "The snacks unionized and walked out over unsafe midnight conditions.",
    5: "Past-you robbed future-you; I witnessed everything, silently humming.",
    6: "At 2 a.m. I'm less appliance, more crime scene with lighting.",
}

DEFAULT_VARIANT = 1


def chosen_line():
    requested_variant = os.environ.get("FRIDGE_EXCUSE_VARIANT")
    if requested_variant is None:
        requested_variant = os.environ.get("ENTRY_VARIANT", "")
    try:
        variant = int(requested_variant.strip())
    except ValueError:
        variant = DEFAULT_VARIANT
    return LINES.get(variant, LINES[DEFAULT_VARIANT])


def main():
    line = chosen_line()
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Free linter for TTS-directed scripts (see references/tts-director.md).

Usage:
    python3 scripts/director_lint.py directed-script.txt [--strip]

Each non-empty line must end with a beat label:  # ROLE ENERGY
Roles: HOOK SETUP DETAIL PROOF DEMO TURN CTA CLOSE. Energy: 1-5.
--strip prints speakable text only (labels removed), for voxcpm_say.py.
Exit code 1 if any ERROR, else 0. Stdlib only, no network, no cost.
"""
import re
import sys

ROLES = {"HOOK", "SETUP", "DETAIL", "PROOF", "DEMO", "TURN", "CTA", "CLOSE"}
LABEL = re.compile(r"^(.*?)\s*#\s*([A-Z]+)\s+([1-5])\s*$")
LEAKED_TAG = re.compile(r"\[[a-zA-Z][^\]]*\]|<[^>]+>|\*\*|__|`|#\w")
EMOJI = re.compile(
    "[\U0001F300-\U0001FAFF☀-➿️]")
STACKED = re.compile(r"[！!？?。.,，、；;：:]{3,}|[！!]{2,}|[，。]{2,}")
DIGITS = re.compile(r"\d")


def main(argv):
    strip = "--strip" in argv
    paths = [a for a in argv[1:] if not a.startswith("--")]
    if len(paths) != 1:
        print(__doc__)
        return 2
    lines = open(paths[0], encoding="utf-8").read().splitlines()
    errors, warnings, spoken = [], [], []
    exclamations = 0
    prev_energy = None
    beats = 0
    for i, raw in enumerate(lines, 1):
        line = raw.strip()
        if not line:
            continue
        m = LABEL.match(line)
        if not m:
            errors.append(f"L{i}: missing beat label '# ROLE ENERGY': {line!r}")
            text, role, energy = line, None, None
        else:
            text, role, energy = m.group(1).strip(), m.group(2), int(m.group(3))
            beats += 1
            if role not in ROLES:
                errors.append(f"L{i}: unknown role {role!r} (use {sorted(ROLES)})")
            if prev_energy is not None and energy == prev_energy and beats > 2:
                warnings.append(
                    f"L{i}: same energy {energy} as previous beat; "
                    "consider a delivery change")
            prev_energy = energy
        spoken.append(text)
        if LEAKED_TAG.search(text):
            errors.append(f"L{i}: leaked tag/markdown would be read aloud: {text!r}")
        if EMOJI.search(text):
            errors.append(f"L{i}: emoji in spoken text: {text!r}")
        if STACKED.search(text):
            warnings.append(f"L{i}: stacked punctuation: {text!r}")
        if DIGITS.search(text):
            warnings.append(
                f"L{i}: digits may be misread; spell out if it matters: {text!r}")
        exclamations += text.count("！") + text.count("!")
        cjk = len(re.findall(r"[一-鿿]", text))
        words = len(re.findall(r"[A-Za-z']+", text))
        if cjk > 30 or words > 24:
            warnings.append(
                f"L{i}: long beat ({cjk} CJK chars / {words} words); "
                "split into shorter sentences")
    if exclamations > max(1, beats // 4):
        warnings.append(
            f"exclamation budget exceeded: {exclamations} for {beats} beats "
            "(aim <=1 per 15 seconds)")
    if strip:
        print("\n".join(spoken))
        return 1 if errors else 0
    for e in errors:
        print("ERROR  ", e)
    for w in warnings:
        print("WARNING", w)
    print(f"{beats} beats, {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

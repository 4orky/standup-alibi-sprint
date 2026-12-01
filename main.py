"""One line that gets you out of the morning standup.

A dozen hand-written one-liners are graded on five counts, the best
one wins, and a second pass sharpens the winner's verbs. The result
goes to /output/entry.txt: exactly one line, 1-180 characters, and
byte-identical on every run.
"""

import os
import sys

OUT_PATH = "/output/entry.txt"
GATE_MAX = 180

TIRED = ("alarm", "traffic", "wifi", "wi-fi", "overslept", "dog ate",
         "parrot", "sick day")

# Every hopeful, with its marks out of ten on each of the five counts:
# a real excuse, a turn nobody saw coming, one breath, a concrete
# detail, and wording nobody has heard a hundred times already.
HOPEFULS = [
    {
        "line": (
            "I missed standup because the elevator held me "
            "between floors and made me listen to its entire "
            "life story before letting me out at 9:07."
        ),
        "marks": {"excuse": 9, "turn": 9, "breath": 8, "detail": 9,
                  "fresh": 9},
    },
    {
        "line": (
            "I joined the wrong video call and spent nine minutes "
            "agreeing with a stranger's quarterly roadmap before "
            "anyone asked who I was."
        ),
        "marks": {"excuse": 9, "turn": 8, "breath": 9, "detail": 9,
                  "fresh": 8},
    },
    {
        "line": (
            "My front door's smart lock picked 9 a.m. for a firmware "
            "update, so I spent standup on the wrong side of my own "
            "door, waving at the doorbell camera."
        ),
        "marks": {"excuse": 9, "turn": 8, "breath": 8, "detail": 9,
                  "fresh": 8},
    },
    {
        "line": (
            "My toddler changed my laptop password to our cat's name "
            "and then forgot the cat, so I spent standup locked out "
            "and negotiating with a three-year-old."
        ),
        "marks": {"excuse": 9, "turn": 8, "breath": 8, "detail": 9,
                  "fresh": 8},
    },
    {
        "line": (
            "The standup link expired while I was five minutes early, "
            "and the replacement invite landed in my spam folder "
            "between two newsletters."
        ),
        "marks": {"excuse": 9, "turn": 8, "breath": 8, "detail": 8,
                  "fresh": 8},
    },
    {
        "line": (
            "I was technically in the meeting, camera on and mic "
            "muted, while my laptop showed the team a very confident "
            "still photo of me nodding."
        ),
        "marks": {"excuse": 8, "turn": 8, "breath": 8, "detail": 9,
                  "fresh": 8},
    },
    {
        "line": (
            "My building chose 9 a.m. for a fire drill and my laptop "
            "chose the same minute to update, so the two of them kept "
            "me on the stairs."
        ),
        "marks": {"excuse": 9, "turn": 8, "breath": 8, "detail": 8,
                  "fresh": 8},
    },
    {
        "line": (
            "My phone autocorrected 'joining standup' to 'joining a "
            "stampede,' and my manager still has questions I cannot "
            "answer."
        ),
        "marks": {"excuse": 7, "turn": 8, "breath": 9, "detail": 8,
                  "fresh": 8},
    },
    {
        "line": (
            "The office coffee machine died, so I spent standup in a "
            "café line while the barista learned my sprint goals "
            "better than my own team."
        ),
        "marks": {"excuse": 7, "turn": 8, "breath": 8, "detail": 8,
                  "fresh": 9},
    },
    {
        "line": (
            "The standup bot marked me absent before I woke up, then "
            "filed my update itself: 'no blockers, still blocked.'"
        ),
        "marks": {"excuse": 7, "turn": 8, "breath": 9, "detail": 8,
                  "fresh": 8},
    },
    {
        "line": (
            "My watch insisted it was 8:59 for forty minutes straight, "
            "and I believed it, because it had never lied to me "
            "before."
        ),
        "marks": {"excuse": 8, "turn": 7, "breath": 9, "detail": 8,
                  "fresh": 7},
    },
    {
        "line": (
            "I spent standup on a video call my grandmother started, "
            "explaining for the fourth time that the little green dot "
            "means I am busy."
        ),
        "marks": {"excuse": 8, "turn": 7, "breath": 8, "detail": 8,
                  "fresh": 7},
    }]


def total_of(marks):
    """Add up one hopeful's five marks."""
    return sum(marks.values())


def choose(hopefuls):
    """Pick the highest-marked line; ties go to the shorter one."""
    best_line = None
    best_key = None
    for hopeful in hopefuls:
        line = hopeful["line"]
        if not 1 <= len(line) <= GATE_MAX:
            raise ValueError("hopeful breaks the gate: %d chars" % len(line))
        if line.strip() != line or "\n" in line:
            raise ValueError("hopeful must be a single clean line")
        lowered = line.lower()
        if any(tired in lowered for tired in TIRED):
            raise ValueError("hopeful leans on a tired joke: %r" % line)
        key = (total_of(hopeful["marks"]), -len(line))
        if best_key is None or key > best_key:
            best_key = key
            best_line = line
    if best_line is None:
        raise ValueError("no hopefuls to choose from")
    return best_line


def tighten(line):
    """Second pass: swap the winner's two slack verbs for sharp ones."""
    slack = "held me between floors and " + "made me listen to"
    sharp = "trapped me between floors and " + "told me"
    if slack not in line:
        raise ValueError("tighten anchor missing: winner moved?")
    fixed = line.replace(slack, sharp)
    if not 1 <= len(fixed) <= GATE_MAX or "\n" in fixed:
        raise ValueError("tightened line breaks the gate: %d chars"
                         % len(fixed))
    return fixed


def run():
    line = tighten(choose(HOPEFULS))
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)
    with open(OUT_PATH, "rb") as handle:
        stored = handle.read()
    if stored != line.encode("utf-8"):
        print("error: entry file differs from the chosen line", file=sys.stderr)
        raise SystemExit(1)
    stored_text = stored.decode("utf-8")
    if not 1 <= len(stored_text) <= GATE_MAX or "\n" in stored_text:
        print("error: stored line breaks the gate", file=sys.stderr)
        raise SystemExit(1)
    print(line)


_IS_MAIN = __name__ == "__main__"
if _IS_MAIN:
    run()

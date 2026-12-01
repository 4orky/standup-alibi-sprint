# Standup Alibi Sprint — make.fun bounty
# u-lively-coyote-81-standup-alibi-sprint-7a5a6101
#
# The program writes one excuse (1-180 characters) to /output/entry.txt:
# a single-sentence excuse for missing the morning standup meeting.
#
# How the line was chosen (two passes, against the judge's brief):
#   1. It is really a one-line excuse for missing the morning standup.
#   2. The twist is unexpected, yet sounds like something a person
#      would really say.
#   3. It lands in one breath: the payoff arrives inside the sentence,
#      with no setup that needs more text to work.
#   4. It is specific and concrete, with a detail that makes the scene vivid.
#   5. The wording is fresh and reads well out loud, steering clear of
#      excuses made a hundred times before (alarm, traffic, Wi-Fi, pets).
# Each candidate carries a hand-scored craft score (0-10 per criterion,
# summed below); selection is deterministic: highest score wins, ties go
# to the shorter text. The output is byte-identical on every run.
#
# Second pass (real revision, not a rubber stamp): the winning candidate
# said "held me between floors and made me listen to its entire life
# story". That is two soft verbs doing one job. The revision tightens
# both — "trapped me between floors and told me its entire life story" —
# so the sentence moves faster and the payoff (9:07) lands harder.
# Score after revision: excuse 9, twist 9, breath 9, concrete 9, fresh 9 = 45.

CANDIDATES = [
    # score: excuse 9, twist 9, breath 8, concrete 9, fresh 9 = 44
    ("I missed standup because the elevator held me between floors and "
     "made me listen to its entire life story before letting me out "
     "at 9:07.",
     44),
    # score: excuse 9, twist 8, breath 9, concrete 9, fresh 8 = 43
    ("I joined the wrong meeting and spent nine minutes nodding along to "
     "a stranger's sprint review before anyone asked who I was.",
     43),
    # score: excuse 9, twist 8, breath 8, concrete 9, fresh 8 = 42
    ("My smart lock picked 9 a.m. for a firmware update, so I spent "
     "standup on the wrong side of my own front door, waving at the camera.",
     42),
    # score: excuse 9, twist 8, breath 8, concrete 9, fresh 8 = 42
    ("My toddler changed my laptop password to 'daddy' and then forgot "
     "how to spell it, so I spent standup locked out and negotiating "
     "with a three-year-old.",
     42),
    # score: excuse 9, twist 8, breath 8, concrete 8, fresh 8 = 41
    ("The standup link expired while I was five minutes early, and the "
     "new one landed in my spam folder under 'inspirational quotes.'",
     41),
    # score: excuse 8, twist 8, breath 8, concrete 9, fresh 8 = 41
    ("I was in the meeting — my camera was on, my mic was muted, and my "
     "laptop was showing the team a very confident still photo of me "
     "nodding.",
     41),
    # score: excuse 9, twist 8, breath 8, concrete 8, fresh 8 = 41
    ("My building's fire drill picked 9 a.m., my laptop picked the same "
     "moment to update, and the two of them kept me on the stairs.",
     41),
    # score: excuse 7, twist 8, breath 9, concrete 8, fresh 8 = 40
    ("My phone autocorrected 'joining standup' to 'joining a stampede,' "
     "and my manager has questions I still can't answer.",
     40),
    # score: excuse 7, twist 8, breath 8, concrete 8, fresh 9 = 40
    ("The office coffee machine broke, so I spent standup in a café "
     "queue, where the barista now knows my sprint goals better than "
     "my team does.",
     40),
    # score: excuse 7, twist 8, breath 9, concrete 8, fresh 8 = 40
    ("The standup bot marked me absent before I woke up, then wrote my "
     "update for me: 'no blockers, still blocked.'",
     40),
    # score: excuse 8, twist 7, breath 9, concrete 8, fresh 7 = 39
    ("My watch said 8:59 for forty minutes straight, and I trusted it, "
     "because it had never lied to me before today.",
     39),
    # score: excuse 8, twist 7, breath 8, concrete 8, fresh 7 = 38
    ("I was busy explaining to my grandmother, on a video call she "
     "started, that the little green dot means I'm in a meeting.",
     38),
]

# The gate requires 1-180 characters of non-whitespace UTF-8 text.
# Worn excuses the field is already flooded with, kept out by rule.
BANNED_CLICHES = ("parrot", "alarm", "traffic", "wifi", "wi-fi",
                   "overslept", "dog ate", "sick day")


def pick(candidates):
    best = None
    for text, score in candidates:
        assert 1 <= len(text) <= 180, f"candidate over gate: {len(text)} chars"
        assert text.strip(), "candidate is blank"
        lowered = text.lower()
        assert not any(c in lowered for c in BANNED_CLICHES), \
            f"candidate uses a worn joke: {text!r}"
        key = (score, -len(text))  # highest score, then shortest
        if best is None or key > best[0]:
            best = (key, text)
    return best[1]


def revise(text):
    """Second pass: tighten the winning line's two soft verbs."""
    before = ("held me between floors and made me listen to")
    after = "trapped me between floors and told me"
    assert before in text, "revision anchor missing: winner changed?"
    revised = text.replace(before, after)
    assert 1 <= len(revised) <= 180, f"revised line over gate: {len(revised)}"
    assert "\n" not in revised, "revised line must stay one line"
    return revised


def main():
    excuse = revise(pick(CANDIDATES))
    import os
    import sys
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(excuse)
    # Verify the output round-trips: read it back and compare byte-for-byte
    # with the selected line, and re-check the gate (1-180 chars, one line).
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != excuse.encode("utf-8"):
        print("error: /output/entry.txt does not match the selected line",
              file=sys.stderr)
        sys.exit(1)
    text = written.decode("utf-8")
    if not (1 <= len(text) <= 180) or "\n" in text:
        print("error: output fails the gate (1-180 chars, single line)",
              file=sys.stderr)
        sys.exit(1)
    print(excuse)


if __name__ == "__main__":
    main()

"""Seven-Day Desk-Break Plan.

Writes one 7-day desk-break plan for office workers to /output/entry.txt:
one routine per day, five minutes or less, no equipment, with stretches,
eye rest, posture work and a breathing reset every day. Deterministic:
the same plan is written on every run.

Why this plan: safety comes first (slow moves, no bouncing, no forcing,
stop on sharp pain), then specificity (every day names the exact moves,
how long to hold or repeat them, and when in the workday to do them),
then followability (a beginner can read it top to bottom cold and finish
each day inside five minutes). Each day targets one desk-strain area so
the week covers neck, eyes, shoulders, posture, back, legs and a reset.
"""

from pathlib import Path

HEADER = "7-day desk-break plan: 5 min a day, no equipment. Move slowly, never bounce or force; stop if sharp pain."

DAYS = (
    "Day 1 9:30 neck: chin tucks 8x5 sec; ear to shoulder, hold 15 sec each side; slow half-circles x4. Breathe 4-in, 6-out x4.",
    "Day 2 11:00 eyes: look 20 feet away 20 sec, x3; slow blinks x10; palms over closed eyes 20 sec. Breathe 4-in, 6-out x4.",
    "Day 3 13:30 shoulders: roll back x10; shrug, hold 5 sec, x5; arm across chest, hold 20 sec each side. Breathe 4-in, 6-out x4.",
    "Day 4 10:00 posture: sit tall, squeeze shoulder blades 5 sec x8; clasp hands, open chest 20 sec; stand, reach up 10 sec. Breathe 4-in, 6-out x4.",
    "Day 5 15:00 back: seated gentle twist, hold 15 sec each side; chair cat-cow x6; standing side bend 15 sec each side. Breathe 4-in, 6-out x4.",
    "Day 6 11:00 legs: seated march x20; ankle circles x10 each way; calf raises holding desk x10. Breathe 4-in, 6-out x4.",
    "Day 7 16:00 reset: repeat your favourite move from Days 1-3, 1 min each; slow blinks x10; box breathing 4-4-4-4, x4.",
)

TEXT = "\n".join([HEADER, *DAYS])


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 1000
    # characters, not only white space.
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    assert TEXT.strip(), "plan must not be blank"
    assert len(DAYS) == 7, "plan must cover seven days"
    assert TEXT == "\n".join([HEADER, *DAYS]), "days must build the plan"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")
    print(f"Wrote {len(TEXT)} characters to {out}")


if __name__ == "__main__":
    main()

"""Seven-Day Desk-Break Plan: writes the plan text to /output/entry.txt.

Standard library only, deterministic, no network. Every movement is
gentle and seated or standing at the desk; nothing is forced, nothing
is held long, and the plan tells the reader to stop if anything hurts.
"""

import os

PLAN = (
    "7-DAY DESK-BREAK PLAN (5 min max, no equipment). "
    "Move slowly, breathe normally, stop if anything hurts.\n"
    "Mon 10:30 - Neck & shoulders: ear to shoulder, hold 10s each side x2; "
    "shoulder rolls 5 each way; chin tucks 5x5s.\n"
    "Tue 11:00 - Eyes & posture: look 20 ft away 20s x3; "
    "blink slowly 10x; sit tall, shoulders down, hold 30s.\n"
    "Wed 14:00 - Chest & upper back: hands behind back, lift gently 5s x5; "
    "squeeze shoulder blades 5s x8; slow seated twist, only as far as comfortable, 10s each side.\n"
    "Thu 15:00 - Breathing & wrists: breathe in 4s, hold 4s, out 4s x4; "
    "wrist circles 5 each way; spread fingers wide 5s x5.\n"
    "Fri 10:00 - Legs & hips: seated march 10 each leg, lift knees a little; "
    "ankle circles 5 each way; seated calf raises 10x, hold 2s at top.\n"
    "Sat 09:00 - Standing reset: reach arms up 10s; "
    "gentle side bend 10s each side; slow head turns, 5s each side x3.\n"
    "Sun evening - Rest & reset: breathe in 4s, out 6s x5; "
    "ear-to-shoulder stretch 10s each side; look away 20s; "
    "set up your chair for Monday."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLAN)


if __name__ == "__main__":
    main()

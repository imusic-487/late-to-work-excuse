import os

ENTRY = (
    "LateLine turns 'sorry, traffic' into a boss-ready excuse in seconds, "
    "so you can text your boss before standup starts. Pick what happened — "
    "stalled train, dead alarm, dog asleep on your keys — then choose "
    "professional, apologetic, or dryly funny for a fresh one-liner in "
    "your voice.\n"
    "• One-tap copy to Slack, email, or Messages\n"
    "• History stops you reusing last Tuesday's traffic\n"
    "• Inserts your new ETA for you\n"
    "Download LateLine and arrive late, never speechless."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()

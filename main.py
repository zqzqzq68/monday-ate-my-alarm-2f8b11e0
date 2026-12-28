"""Monday Ate My Alarm: one funny excuse line, written to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late — Monday ate my alarm, pawned my keys for coffee, "
    "and my patience is still in its stomach, filing a complaint."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

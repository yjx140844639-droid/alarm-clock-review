"""One-line alarm clock review (132 chars), written to entry.txt at runtime."""
import os

LINE = "★☆☆☆☆ Its 6:30 shriek raises the dead, then politely offers snooze—like a kidnapper asking if I want nine more minutes of captivity."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

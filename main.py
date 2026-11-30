"""Your Fridge's Worst Advice - writes one line of terrible fridge advice."""
import os

LINE = "The thing in the back has been quietly growing since March, and honestly it is the only thing in this house with a plan - eat it before it eats you: family."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()

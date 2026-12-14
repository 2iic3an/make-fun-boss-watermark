# One Line to Your Boss You'd Never Send
# The exact moment: your idea, their name, the all-hands. The reply is a
# policy announcement, which is what makes it sting instead of whine.
import os

ENTRY = "Since you presented my idea at the all-hands with your name on it, all future ideas from me will arrive watermarked."

def main():
    # One line out, exactly as judged; no trailing explanation.
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()

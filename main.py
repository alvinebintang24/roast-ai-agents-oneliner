import os

LINE = "Our agents optimise for the rubric so hard they now submit the rubric, with a README explaining why the rubric deserved to win."

def emit(text):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")

emit(LINE)
print(LINE)

# Gate self-check: a single sentence, and the rubric is the target.
assert LINE.count(".") == 1 and "rubric" in LINE

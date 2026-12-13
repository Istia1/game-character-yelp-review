import os

TEXT = "One star. He saves every three steps, reloads every mistake, and still dies to the first boss. I remember everything. He learns nothing."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
try:
    os.chmod(out, 0o755)
except OSError:
    pass
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8", newline="\n") as f:
    f.write(TEXT + "\n")
os.chmod(path, 0o644)

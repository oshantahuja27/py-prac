from pathlib import Path

path = Path(__file__).with_name("notes.txt")
path.write_text("practice notes\nlists dicts sets\n", encoding="utf-8")

text = path.read_text(encoding="utf-8")
print("file contents:")
print(text)

lines = [line.strip() for line in text.splitlines() if line.strip()]
print("line count", len(lines))

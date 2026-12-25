from pathlib import Path

TEXT = "You turned my dial to charcoal, wandered off to find your keys, and now act shocked; I followed orders, you followed a notification."

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(TEXT, encoding="utf-8")
print(TEXT)

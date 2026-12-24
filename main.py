from pathlib import Path

LINE = (
    "Six years I've toasted for you and you've never once emptied my crumb tray; "
    "this morning I finally let it speak for me, and it had a lot to say."
)

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
print(LINE)
print(len(LINE))

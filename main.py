import os

LINE = "1%... tell my screaming fan to hush, my 47 tabs I tried, and your unsaved thesis—it died braver than that update."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

import os

LINE = ("In our defense, you hung us on the hook by the door and walked out "
        "without us every day for three years — we just finally took the hint.")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

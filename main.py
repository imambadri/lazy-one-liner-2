import os

LINE = "My motivation and I are in a long-distance relationship — it only texts 'soon' and never shows up for chores."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

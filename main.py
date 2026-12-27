"""I Applauded at 85 Decibels — a kitchen smoke detector reviews dinner."""
import os

LINE = "One star: Dave burned the anniversary salmon, waved a towel at my alarm three times, and told Mia it was blackened on purpose while I screamed through dinner."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

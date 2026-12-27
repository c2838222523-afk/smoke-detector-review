"""I Applauded at 85 Decibels — a kitchen smoke detector reviews dinner."""
import os

LINE = "One star. Dave torched Mia's anniversary salmon, fanned me silent with a tea towel 3 times, called it 'blackened on purpose,' and I applauded all 4 courses at 85 decibels."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

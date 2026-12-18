import os

LINE = "I don't crash every night at 11, I clock out — you streamed your ex's wedding in 4K to the TV, tablet, and a fridge I never agreed to meet."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

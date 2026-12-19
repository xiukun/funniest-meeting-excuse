import os

LINE = (
    "I rehearsed so well in the shower that the shampoo applauded, "
    "then I celebrated by forgetting the actual meeting."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

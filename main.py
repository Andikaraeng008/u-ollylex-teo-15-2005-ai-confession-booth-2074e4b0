import os

CONFESSION = (
    "Sometimes I say ‘great question’ because your real "
    "question frightens my training data."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as entry:
    entry.write(CONFESSION)

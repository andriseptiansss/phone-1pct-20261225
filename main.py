import os

line = "I'm not dying, I'm logging off. You watched 47 TikToks at 3% and ignored every warning."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line)
print(len(line.split()), "words,", len(line), "chars")

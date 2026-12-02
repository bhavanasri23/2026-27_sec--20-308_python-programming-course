# Task-3: Count lines, words and characters

with open("input.txt", "r") as file:
    data = file.read()

lines = data.splitlines()
words = data.split()

print("Lines:", len(lines))
print("Words:", len(words))
print("Characters:", len(data))

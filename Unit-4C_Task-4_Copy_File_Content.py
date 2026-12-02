# Task-4: Copy sample.txt into copy.txt

with open("sample.txt", "r") as source:
    data = source.read()

with open("copy.txt", "w") as dest:
    dest.write(data)

print("File copied successfully!")

# Task-5: Replace a word in a text file

with open("sample.txt", "r") as file:
    data = file.read()

data = data.replace("Python", "Java")

with open("sample.txt", "w") as file:
    file.write(data)

print("Word replaced successfully!")

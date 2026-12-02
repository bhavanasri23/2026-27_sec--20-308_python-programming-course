# Unit-4C Task-1: Read a text file and display its content

try:
    with open("sample.txt", "r") as file:
        content = file.read()
        print("Content of sample.txt:")
        print(content)
except FileNotFoundError:
    print("sample.txt file not found! Please create sample.txt first.")

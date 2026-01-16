# Basic structure of try-except blocks
try:
    with open('example.txt', 'r') as file:
        data = file.read()
except FileNotFoundError:
    print("File not found. Please check the file path.")


# Advanced errror handling with finally and custom errors
try:
    file = open('example.txt', 'r')
    data = file.read()
except FileNotFoundError:
    print("File not found.")
finally:
    file.close()
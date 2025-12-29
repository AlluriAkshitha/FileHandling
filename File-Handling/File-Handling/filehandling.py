with open("example.txt", "w") as file:
    file.write("Easy and powerful file handling in Python.\n")

with open("example.txt", "a") as file:
    file.write("Appending new line to the file.\n")

with open("example.txt", "r") as file:
    print(file.read())

with open("students.txt", "w") as file:
    file.write("Name: Vaishnavi\n")

with open("students.txt", "a") as file:
    file.write("Grade: A\n")

print("File operations completed successfully")

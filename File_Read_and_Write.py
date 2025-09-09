with open("input.txt", "s") as infile:

    content = infile.read()

modified_content = content.upper()

with open("output.txt", "w") as outfile:

    outfile.write(modified_content)

print("Changes have been made and saved. Please find output.txt")

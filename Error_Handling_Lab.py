filename = input("Enter the filename to read: ")

try:
    with open(filename, "r") as infile:
        content = infile.read()

    modified_content = content.upper()

    with open("output.txt", "w") as outfile:
        outfile.write(modified_content)

    print("File has been modified and saved as output.txt")

except FileNotFoundError:
    print("Error: The file does not exist.")
except PermissionError:
    print("Error: You do not have permission to read this file.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")

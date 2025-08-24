try:
    with open("input.txt", "r") as file:
        data = file.read()

    modified_data = data.upper()

    with open("output.txt", "w") as outfile:
        outfile.write(modified_data)

    print("File processed successfully ✔ Check output.txt")

    filename = input("Enter file name: ")
    with open(filename, "r") as infile:
        content = infile.read()
        print("File content:\n", content)

except FileNotFoundError:
    print("File not found. Check file name.")
except Exception as e:
    print(f"⚠️ An unexpected error occurred: {e}")

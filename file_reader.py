with open("input.txt", "r") as file:
    data=file.read()

    modified_data = data.upper()

with open("output.txt", "w") as outfile:
    content=outfile.write(modified_data)

    print("File processed succefully✔ check output.txt")


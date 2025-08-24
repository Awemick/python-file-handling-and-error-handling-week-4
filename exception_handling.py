try :
    filename = input("Enter file name:")
    with open(filename, "r") as infile:
        content=infile.read()
        print("File content:\n", content)
except FileNotFoundError:
        print("File not found.Check file name. ")    
except Exception as e:
    print(f"⚠️ An unexpected error occurred: {e}")       
    
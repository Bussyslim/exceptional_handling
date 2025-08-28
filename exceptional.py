def main():
    # Ask the user for a filename
    filename = input("Enter the name of the file to read: ")

    try:
        # Try to open and read the file
        with open(filename, "r") as infile:
            content = infile.read()
        
        # Modify the content (example: convert to uppercase)
        modified_content = content.upper()
        
        # Create a new filename for the modified version
        new_filename = "modified_" + filename

        # Write the modified content to a new file
        with open(new_filename, "w") as outfile:
            outfile.write(modified_content)
        
        print(f"Modified file has been saved as '{new_filename}'.")

    except FileNotFoundError:
        print("Error: The file does not exist.")
    except PermissionError:
        print("Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()

# opening files
open()
open('example.txt', "r")  # default is read mode
open('example.txt', 'r')  # read mode
open('example.txt', 'w')  # write mode
open('example.txt', 'a')  # append mode 
open('example.txt', 'b')  # binary mode


# reading files
# read() reads the entire file
# readline() reads a single line
# readlines() reads all lines into a list
file = open('example.txt', 'r')
content = file.read()
print(content)


# writing files
file = open('example.txt', 'w')
file.write("Hello, World!")
file.close()

# Create input.txt with at least 5 lines of text
with open('input.txt', 'w') as file:
    file.write("The quick brown fox jumps over the lazy dog.\n")
    file.write("Python is a powerful programming language.\n")
    file.write("Programming helps solve complex problems.\n")
    file.write("Practice makes perfect in coding.\n")
    file.write("Files are essential for data storage.\n")
    file.write("This is the sixth line for extra content.\n")


def process_text_file():
    try:
        # Read the content of input.txt
        with open('input.txt', 'r', encoding='utf-8') as input_file:
            content = input_file.read()

        # Convert all text to uppercase
        uppercase_content = content.upper()

        # Count the number of words in the file (split on any whitespace)
        word_count = len(content.split())

        # write the processed text and word count to output.txt
        with open('output.txt', 'w', encoding='utf-8') as output_file:
            output_file.write("PROCESSED TEXT (UPPERCASE):\n")
            output_file.write("=" * 30 + "\n")
            output_file.write(uppercase_content)
            output_file.write("\n" + "=" * 30 + "\n")
            output_file.write(f"\nWord Count: {word_count}\n")

        # print success message
        print("✅ Success! File 'output.txt' has been created.")
        print(f"📊 Word count: {word_count}")

        return True
    
    except FileNotFoundError:
        print("❌ Error: 'input.txt' file not found.")
        print("Please create 'input.txt' first with at least 5 lines of text.")
        return False
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")
        return False
    
# Alternative: all-in-one script to create input.txt and process it
def complete_solution():
    # Create input.txt if it doesn't exist OR is empty
    try:
        needs_seed = False
        try:
            with open('input.txt', 'r', encoding='utf-8') as file:
                needs_seed = file.read().strip() == ""
        except FileNotFoundError:
            needs_seed = True

        if needs_seed:
            print("Creating 'input.txt' with sample content...")
            with open('input.txt', 'w', encoding='utf-8') as file:
                lines = [
                    "The quick brown fox jumps over the lazy dog.",
                    "Python is a powerful programming language.",
                    "Programming helps solve complex problems.",
                    "Practice makes perfect in coding.",
                    "Files are essential for data storage.",
                ]
                file.write("\n".join(lines) + "\n")
            print("✅ Created input.txt with sample content.")
    except OSError as e:
        print(f"❌ Error while creating/validating input.txt: {e}")
        return

    # Process the text file
    process_text_file()

# Run the complete solution
if __name__ == "__main__":
    complete_solution()
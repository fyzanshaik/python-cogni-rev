# file operations can only be done by the pythnss inbuilt os oackage so we immport it
import os

# 1. Writing to Files
# Use 'w' when: Creating new file or replacing entire content
# What happens: Creates new file if doesn't exist, overwrites if exists
with open("sample.txt", "w") as file:
    file.write("Hello World!\n")
    file.write("Line 2\n")

# Use 'a' when: Adding to existing file without losing data
# What happens: Creates new file if doesn't exist, appends if exists
with open("sample.txt", "a") as file:
    file.write("Appended line\n")

# 2. Reading Files
# Use read() when: Need entire file content as string
# What happens: Loads whole file into memory
with open("sample.txt", "r") as file:
    content = file.read()
    print("Full content:", content)

# Use readline() when: Reading one line at a time
# What happens: Reads only current line, memory efficient
with open("sample.txt", "r") as file:
    first_line = file.readline()
    second_line = file.readline()
    print("First line:", first_line.strip())

# Use readlines() when: Need all lines as a list
# What happens: Loads all lines into memory as list
with open("sample.txt", "r") as file:
    lines = file.readlines()
    print("All lines:", lines)

# Use for loop when: Processing large files line by line (most memory efficient)
# What happens: Reads one line at a time, doesn't load entire file
with open("sample.txt", "r") as file:
    for line in file:
        print("Processing:", line.strip())

# 3. What happens when file doesn't exist?
try:
    # Reading non-existent file - raises FileNotFoundError
    with open("nonexistent.txt", "r") as file:
        content = file.read()
except FileNotFoundError:
    print("File not found when trying to read!")

try:
    # Writing to non-existent file - creates new file
    with open("newfile.txt", "w") as file:
        file.write("This creates a new file")
    print("New file created successfully")
except Exception as e:
    print(f"Error creating file: {e}")

try:
    # Appending to non-existent file - creates new file
    with open("anotherfile.txt", "a") as file:
        file.write("This also creates a new file")
    print("File created with append mode")
except Exception as e:
    print(f"Error: {e}")

# 4. File Modes Summary
# 'r' - Read only (file must exist, raises error if not)
# 'w' - Write only (creates new file or overwrites existing)
# 'a' - Append only (creates new file or adds to end of existing)
# 'r+' - Read and write (file must exist)
# 'w+' - Write and read (creates new or overwrites existing)
# 'a+' - Append and read (creates new or appends to existing)

# 5. File Information
# Check if file exists before reading
if os.path.exists("sample.txt"):
    print("File exists")
    file_size = os.path.getsize("sample.txt")
    print(f"File size: {file_size} bytes")

# 6. When to use each operation:
# read() - Small files, need all content at once
# readline() - Need to process line by line with control
# readlines() - Medium files, need all lines as list for processing
# for loop - Large files, most memory efficient, process line by line
# write() - Creating new content or completely replacing existing
# append() - Adding new content while keeping existing data

# 7. Cleanup
files_to_clean = ["sample.txt", "newfile.txt", "anotherfile.txt"]
for filename in files_to_clean:
    if os.path.exists(filename):
        os.remove(filename)
        print(f"Cleaned up {filename}")

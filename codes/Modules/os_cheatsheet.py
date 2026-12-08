import os

os.getcwd()                     # Current working directory
os.listdir()                    # List files/folders
os.mkdir("folder")              # Create folder

os.path.join("a", "b.txt")      # Build path
os.path.exists("file.txt")      # Check existence
# os.path.split(path)             # Split directory + filename
# os.path.basename(path)          # Get filename

os.rename("old.txt", "new.txt") # Rename
os.remove("file.txt")           # Delete file
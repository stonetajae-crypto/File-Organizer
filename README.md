# File-Organizer
A Python-based file organizer that automatically sorts files into categorized folders based on their file extensions. Uses the `os` and `shutil` libraries to automate directory management and keep files organized.
Python File Organizer

Features:

Automatic File Sorting: Organizes files based on their extensions.

Folder Creation: Automatically creates folders for each file category if they do not already exist.

Multiple File Types: Supports images, documents, music, and Python files.

Other Category: Files with unsupported extensions are placed into an "Other" folder.

Directory Selection: Allows users to specify which directory they want to organize.

Technologies Used:

Python 3

os – Handles file paths, directory listings, and folder creation.

shutil – Moves files between directories.

Installation

Clone the repository:

git clone https://github.com/your-username/python-file-organizer.git

Navigate to the project directory:

cd python-file-organizer

Make sure Python 3 is installed.

Usage

Run the Python script:

python file_organizer.py

Enter the directory path when prompted:

enter a file path : C:\Users\YourName\Downloads

The script will automatically create categorized folders and move the files into them.

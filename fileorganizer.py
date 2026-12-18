import os
import shutil

file = input("enter a file path :")
path = os.listdir(file)

extension_map = {
    ".jpg": "Images",
    ".png": "Images",
    ".pdf": "Documents",
    ".docx": "Documents",
    ".mp3": "Music",
    ".wav": "Music",
    ".py": "Python"
}

for i in path:
    full_path = os.path.join(file, i)
    if not os.path.isfile(full_path):
        continue

    name, extension = os.path.splitext(i)
    category = extension_map.get(extension, "Other")
    file_home = os.path.join(file, category)
    os.makedirs(file_home, exist_ok=True)

    final_destination = os.path.join(file_home,i)
    shutil.move(full_path,final_destination)
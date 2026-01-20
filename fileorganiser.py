import os
import shutil
import sys

script_dir = os.path.dirname(os.path.abspath(__file__))
folder_path = os.path.join(script_dir, "Test_Folder")

print(f"CWD: {os.getcwd()}")
print(f"Looking at folder: {folder_path}")

if not os.path.exists(folder_path):
    print("Folder does not exist.")
    sys.exit(1)

files = os.listdir(folder_path)
print("Entries:", files)
if not files:
    print("No files found in folder.")

moved = 0
for file in files:
    file_path = os.path.join(folder_path, file)

    if os.path.isfile(file_path):
        name, ext = os.path.splitext(file)
        ext = ext.lower()

        if ext in [".jpg", ".png"]:
            folder_name = "Images"
        elif ext == ".txt":
            folder_name = "Documents"
        elif ext == ".mp3":
            folder_name = "Audio"
        elif ext == ".mp4":
            folder_name = "Videos"
        else:
            folder_name = "Others"

        destination = os.path.join(folder_path, folder_name)

        os.makedirs(destination, exist_ok=True)

        shutil.move(file_path, destination)

        print(f"Moved {file} to {folder_name}")
        moved += 1
    else:
        print(f"Skipping directory: {file}")

print(f"Done. Moved {moved} files.")




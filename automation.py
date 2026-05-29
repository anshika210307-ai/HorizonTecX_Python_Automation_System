# Task Automation Script

import os
import shutil

print("🤖 TASK AUTOMATION SCRIPT")

# Create a folder automatically
folder_name = "Automated_Folder"

if not os.path.exists(folder_name):
    os.mkdir(folder_name)
    print("✅ Folder Created Successfully!")
else:
    print("⚠ Folder Already Exists!")

# Create a text file automatically
file_path = os.path.join(folder_name, "sample.txt")

with open(file_path, "w") as file:
    file.write("This file was created using Python automation.")

print("✅ File Created Successfully!")

# Copy the file
copy_path = os.path.join(folder_name, "sample_copy.txt")

shutil.copy(file_path, copy_path)

print("✅ File Copied Successfully!")

print("🎉 Automation Task Completed!")
import os
import shutil

src_dir = r"c:\Users\Keyur\Desktop\Awd_project"
dest_dir = r"c:\Users\Keyur\Desktop\Dream_Car_Store_Submission"

os.makedirs(dest_dir, exist_ok=True)

files_to_copy = [
    "Dream_Car_Store_Project_Report.pdf",
    "START_WEBSITE.bat",
    "STOP_WEBSITE.bat",
    "PROJECT_SUBMISSION_GUIDE.txt"
]

for filename in files_to_copy:
    src_path = os.path.join(src_dir, filename)
    dest_path = os.path.join(dest_dir, filename)
    if os.path.exists(src_path):
        shutil.copy2(src_path, dest_path)
        print(f"Copied: {filename} -> {dest_path}")
    else:
        print(f"File not found: {src_path}")

print("Submission folder prepared successfully!")

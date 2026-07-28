import os
import shutil

def copy_screenshots():
    src_dir = r"C:\Users\goldi\OneDrive\Documents\software_testing project\screenshots"
    dest_dir = r"C:\Users\goldi\.gemini\antigravity\brain\0a4eafbd-e079-4827-8521-c21cf2234fda"
    
    if not os.path.exists(src_dir):
        print(f"Source dir does not exist: {src_dir}")
        return

    files = os.listdir(src_dir)
    print(f"Screenshots found in source: {files}")
    for file in files:
        if file.endswith(".png"):
            shutil.copy(os.path.join(src_dir, file), os.path.join(dest_dir, file))
            print(f"Copied {file} to {dest_dir}")

if __name__ == "__main__":
    copy_screenshots()

import os
import shutil
def copy_static(source_dir, destination_dir):
    if not os.path.exists(destination_dir):
        os.mkdir(destination_dir)
    all_files = os.listdir(source_dir)
    for file in all_files:
        file_path = os.path.join(source_dir, file)
        if os.path.isfile(file_path):
            dest_path = os.path.join(destination_dir, file)
            shutil.copy(file_path, dest_path)
            print(f"Copying {file_path} to {dest_path}")
        elif os.path.isdir(file_path):
            copy_static(file_path, os.path.join(destination_dir, file))
    


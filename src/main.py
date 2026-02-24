from textnode import *
from copystatic import *
import os
import shutil
def main():
    destination_dir = os.path.join(os.getcwd(), "public")
    if os.path.exists(destination_dir):
        shutil.rmtree(destination_dir)
    copy_static(os.path.join(os.getcwd(), "static"), destination_dir)
if __name__ == "__main__":
    main()
from textnode import *
from copystatic import *
import os
import shutil
from gencontent import *
def main():
    destination_dir = os.path.join(os.getcwd(), "public")
    if os.path.exists(destination_dir):
        shutil.rmtree(destination_dir)
    copy_static(os.path.join(os.getcwd(), "static"), destination_dir)
    generate_page(os.path.join(os.getcwd(), "content", "index.md"), os.path.join(os.getcwd(), "template.html"), os.path.join(destination_dir, "index.html"))
if __name__ == "__main__":
    main()
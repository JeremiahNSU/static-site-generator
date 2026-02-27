from textnode import *
from copystatic import *
import os
import shutil
from gencontent import *
import sys
def main():
    destination_dir = os.path.join(os.getcwd(), "docs")
    if os.path.exists(destination_dir):
        shutil.rmtree(destination_dir)
    copy_static(os.path.join(os.getcwd(), "static"), destination_dir)
    
    # generate_pages_recursive(os.path.join(os.getcwd(), "content"), os.path.join(os.getcwd(), "template.html"), destination_dir)
    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"
    # generate_page(os.path.join(os.getcwd(), "content", "index.md"), os.path.join(os.getcwd(), "template.html"), os.path.join(destination_dir, "index.html"), basepath)
    generate_pages_recursive( os.path.join(os.getcwd(), "content"), os.path.join(os.getcwd(), "template.html"), destination_dir, basepath)

if __name__ == "__main__":
    main()
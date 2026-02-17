from textnode import TextNode, TextType
# import re

def markdown_to_blocks(markdown):
    lines = markdown.split("\n\n")
    blocks = []
    for line in lines:
        if line == "" or line.isspace():
            continue
        if line[-1] == "\n":
            line = line.strip()+"\n"
        if lines[-1] == line:
            line = line.strip()
        else:
            line = line.strip()
        blocks.append(line)
    return blocks

if __name__ == "__main__":
    md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
    blocks = markdown_to_blocks(md)
    print(blocks)
    
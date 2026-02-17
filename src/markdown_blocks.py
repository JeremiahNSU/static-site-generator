from textnode import TextNode, TextType
from enum import Enum
# import re
class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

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

def block_to_block_type(block):
    if (block.startswith("# ") or block.startswith("## ") 
        or block.startswith("### ") or block.startswith("#### ") 
        or block.startswith("##### ") or block.startswith("###### ")):
        return BlockType.HEADING
    elif block.startswith("- "):
        return BlockType.UNORDERED_LIST
    elif block.startswith("1. "):
        lines = block.split("\n")
        for i, line in enumerate(lines):
            if not line.startswith(f"{i+1}. "):
                return BlockType.PARAGRAPH            
        return BlockType.ORDERED_LIST
    elif block.startswith(">"):
        return BlockType.QUOTE
    elif block.startswith("```\n") and block.endswith("```"):
        return BlockType.CODE
    else:
        return BlockType.PARAGRAPH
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
    
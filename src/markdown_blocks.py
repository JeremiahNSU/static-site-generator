from textnode import TextNode, TextType, text_node_to_html_node
from html import HTMLNode, LeafNode, ParentNode
from enum import Enum
from inline_markdown import *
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

def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    html_child_nodes = []
    for block in blocks:
        block_type = block_to_block_type(block)
        if block == "" or block.isspace():
            continue
        if block_type == BlockType.HEADING:
            counter_for_header = 0
            for i in block:
                if i == "#":
                    counter_for_header +=1
                    continue
                break
            edited_block = markdown_heading_block_to_heading_node(block, counter_for_header)
            html_child_nodes.append(edited_block) ##Heading logic DONE!!
        elif block_type == BlockType.UNORDERED_LIST:
            edited_block = markdown_unordered_list_to_html_unordered_list(block)
            html_child_nodes.append(edited_block)
        elif block_type == BlockType.ORDERED_LIST:
            edited_block = markdown_ordered_list_to_html_ordered_list(block)
            html_child_nodes.append(edited_block)
        elif block_type == BlockType.QUOTE:
            edited_block = markdown_quote_to_html_quote(block)
            html_child_nodes.append(edited_block)
        elif block_type == BlockType.CODE:
            edited_block = markdown_code_to_html_code(block)
            html_child_nodes.append(edited_block)
        else: #paragraph logic DONE!!
            html_child_nodes.append(markdown_paragraph_block_to_paragraph_node(block))
    html_node = ParentNode("div", html_child_nodes)
    return html_node
def text_to_child_html_nodes(text):
    text_nodes = text_to_text_nodes(text)
    html_child_nodes = []
    for text_node in text_nodes:
        html_node = text_node_to_html_node(text_node)
        html_child_nodes.append(html_node)
    return html_child_nodes
def markdown_paragraph_block_to_paragraph_node(block):
    block = block.replace("\n", " ")
    chidredn = text_to_child_html_nodes(block)
    return ParentNode("p", chidredn)
def markdown_heading_block_to_heading_node(heading_block, counter_for_header=1):
    new_heading_block = heading_block[counter_for_header+1:]
    children = text_to_child_html_nodes(new_heading_block)
    return ParentNode(f"h{counter_for_header}", children)
def markdown_quote_to_html_quote(quote_block):
    quotes = quote_block.split("\n")
    for i, quote in enumerate(quotes):
        if quote.startswith("> "):
            quotes[i] = quote[2:]
        elif quote.startswith(">"):
            quotes[i] = quote[1:]
    children = text_to_child_html_nodes("\n".join(quotes))
    return ParentNode("blockquote", children)
def markdown_code_to_html_code(code_block):
    code = code_block[4:-3]
    code_text_node = TextNode(code, TextType.CODE)
    new_code = text_node_to_html_node(code_text_node)
    return HTMLNode("pre", None, children=[new_code])
def markdown_ordered_list_to_html_ordered_list(ordered_list_block): 
    ordered_text_list = ordered_list_block.split("\n")
    li_nodes = []
    
    for i, line in enumerate(ordered_text_list):
        if line.startswith(f"{i+1}. "):
            digits = len(str(i+1))
            ordered_text_list[i] = line[digits+2:]
            children = text_to_child_html_nodes(ordered_text_list[i])
            li_nodes.append(ParentNode("li", children))
    return HTMLNode("ol", None, children=li_nodes)
def markdown_unordered_list_to_html_unordered_list(unordered_list_block): 
    unordered_list = unordered_list_block.split("\n")
    li_nodes = []
    for i, line in enumerate(unordered_list):
        if line.startswith("- "):
            unordered_list[i] = line[2:]
            children = text_to_child_html_nodes(unordered_list[i])
            li_nodes.append(ParentNode("li", children))
    return HTMLNode("ul", None, children=li_nodes)


# if __name__ == "__main__":
#     md = """
# This is **bolded** paragraph
# text in a p
# tag here

# This is another paragraph with _italic_ text and `code` here

# """
#     node = markdown_to_html_node(md)
#     print(node)
    
from textnode import TextNode, TextType
import re

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        if delimiter not in node.text:
            new_nodes.append(node)
            continue
        if (node.text.count(delimiter))%2 != 0:
            raise ValueError(f"Delimiter '{delimiter}' should appear an even number of times in node text: '{node.text}'")
        parts = node.text.split(delimiter)
        for i, part in enumerate(parts):
            if part == "":
                continue
            if i % 2 == 0:
                new_nodes.append(TextNode(part, TextType.TEXT))
            else:
                new_nodes.append(TextNode(part, text_type))
    return new_nodes

def extract_markdown_images(text):
    image_urls_and_alts = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    if len(image_urls_and_alts) == 0:
        return []
    return image_urls_and_alts

def extract_markdown_links(text):
    link_text_and_urls = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    if len(link_text_and_urls) == 0:
        return []
    return link_text_and_urls
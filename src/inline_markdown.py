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

def split_nodes_image(old_nodes):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        image_urls_and_alts = extract_markdown_images(node.text)
        if len(image_urls_and_alts) == 0:
            new_nodes.append(node)
            continue
        parts = re.split(r"!\[[^\[\]]*\]\([^\(\)]*\)", node.text)
        for i in range(len(parts)):
            part = parts[i]
            if part != "":
                new_nodes.append(TextNode(part, TextType.TEXT))
            if i < len(image_urls_and_alts):
                alt_text, url = image_urls_and_alts[i]
                new_nodes.append(TextNode(alt_text, TextType.IMAGE, url))
    return new_nodes

def split_nodes_link(old_nodes):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        link_text_and_urls = extract_markdown_links(node.text)
        if len(link_text_and_urls) == 0:
            new_nodes.append(node)
            continue
        parts = re.split(r"(?<!!)\[[^\[\]]*\]\([^\(\)]*\)", node.text)
        for i in range(len(parts)):
            part = parts[i]
            if part != "":
                new_nodes.append(TextNode(part, TextType.TEXT))
            if i < len(link_text_and_urls):
                link_text, url = link_text_and_urls[i]
                new_nodes.append(TextNode(link_text, TextType.LINK, url))
        
    return new_nodes

def text_to_text_nodes(text):
    nodes = [TextNode(text, TextType.TEXT)]
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    return nodes
# if __name__ == "__main__":
#     # Example usage
#     text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
#     new_nodes = text_to_text_nodes(text)
#     for node in new_nodes:
#         print(node)
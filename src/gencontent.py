import os

from markdown_blocks import markdown_to_html_node
def extract_title(markdown):
    lines = markdown.splitlines()
    for line in lines:
        if line.startswith("# "):
            return line[2:].strip()
    raise Exception("No title found in the markdown content.")

def generate_page(from_path, template_path, dest_path):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path, 'r') as f:
        markdown_content = f.read()
    with open(template_path, 'r') as f:
        template_content = f.read()
    title = extract_title(markdown_content)
    html_String = markdown_to_html_node(markdown_content).to_html()
    
    
    page_content = template_content.replace("{{ Title }}", title).replace("{{ Content }}", html_String)
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    
    with open(dest_path, 'w') as f:
        f.write(page_content)
import os

from markdown_blocks import markdown_to_html_node
def extract_title(markdown):
    lines = markdown.splitlines()
    for line in lines:
        if line.startswith("# "):
            return line[2:].strip()
    raise Exception("No title found in the markdown content.")

def generate_page(from_path, template_path, dest_path, basepath="/"):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path, 'r') as f:
        markdown_content = f.read()
    with open(template_path, 'r') as f:
        template_content = f.read()
    title = extract_title(markdown_content)
    html_String = markdown_to_html_node(markdown_content).to_html()
    page_content = template_content.replace("{{ Title }}", title).replace("{{ Content }}", html_String)
    page_content = page_content.replace('href="/', f'href="/{basepath}')
    page_content = page_content.replace('src="/', f'src="{basepath}')
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    
    with open(dest_path, 'w') as f:
        f.write(page_content)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath="/"):
    with open(template_path, 'r') as f:
        template_content = f.read()
    for root, dirs, files in os.walk(dir_path_content):
        for file in files:
            if file.endswith(".md"):
                with open(os.path.join(root, file), 'r') as f:
                    markdown_content = f.read()
                title = extract_title(markdown_content)
                html_content = markdown_to_html_node(markdown_content).to_html()
                
                page_content = template_content.replace("{{ Title }}", title).replace("{{ Content }}", html_content)
                page_content = page_content.replace('href="/', f'href="{basepath}')
                page_content = page_content.replace('src="/', f'src="{basepath}')
                relative_dir = os.path.relpath(root, dir_path_content)
                dest_dir = os.path.join(dest_dir_path, relative_dir)
                dest_filename = os.path.splitext(file)[0] + ".html"
                dest_path = os.path.join(dest_dir, dest_filename)
                os.makedirs(dest_dir, exist_ok=True)
                with open(dest_path, 'w') as f:
                    f.write(page_content)
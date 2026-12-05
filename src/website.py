from pathlib import Path
from extract import extract_title
from markdown_blocks import markdown_to_html_node
import os, shutil

def copy_static(static: str, docs:str) -> None:
    for name in os.listdir(static):
        object_path = os.path.join(static, name)
        if os.path.isfile(object_path):
            shutil.copy(object_path, os.path.join(docs, name))
        else:
            os.mkdir(os.path.join(docs, name))
            copy_static(object_path, os.path.join(docs, name))

def generate_page(from_path, template_path, dest_path, basepath):
    print(f'Generating page from {from_path} to {dest_path} using {template_path}')
    
    with open(from_path) as f:
        md_file = f.read()

    with open(template_path) as f:
        template_file = f.read()

    content = markdown_to_html_node(md_file).to_html()
    title = extract_title(md_file)

    template_file = template_file.replace("{{ Title }}", title)
    template_file = template_file.replace("{{ Content }}", content)
    template_file: str = template_file.replace('href="/', f'href="{basepath}')
    template_file: str = template_file.replace('src="/', f'src="{basepath}')

    os.makedirs(os.path.dirname(dest_path), exist_ok=True)

    with open(dest_path, mode='w') as f:
        f.write(template_file)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    for name in os.listdir(dir_path_content):
        name_path = Path(name)
        object_path = os.path.join(dir_path_content, name)
        if os.path.isfile(object_path) and name.endswith(".md"):
            dest_path = Path(os.path.join(dest_dir_path, name)).with_suffix(".html")            
            generate_page(object_path, template_path, dest_path, basepath)
        elif os.path.isdir(object_path):
            generate_pages_recursive(object_path, template_path, os.path.join(dest_dir_path, name), basepath)

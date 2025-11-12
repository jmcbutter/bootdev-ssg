from htmlnode import markdown_to_html_node, extract_title
import os
import shutil
import pathlib
import sys

def replace_from_directory(source_path, dest_path):
    if os.path.exists(dest_path):
        shutil.rmtree(dest_path)
    os.mkdir(dest_path)
        
    source_listing = os.listdir(source_path)
    for path in source_listing:
        abs_source_path = os.path.join(source_path, path)
        abs_dest_path = os.path.join(dest_path, path)
        if os.path.isfile(abs_source_path):
            shutil.copy(abs_source_path, abs_dest_path)
        else:
            replace_from_directory(abs_source_path, abs_dest_path)

def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path, 'r') as ff:
        md = ff.read()
    with open(template_path, 'r') as tf:
        template = tf.read()

    if md:
        html = markdown_to_html_node(md).to_html()
        title = extract_title(md)

    if template:
        template = template.replace("{{ Title }}", title).replace("{{ Content }}", html)
        template = template.replace("href=\"/", f"href=\"{basepath}")
        template = template.replace("src=\"/", f"src=\"{basepath}")        

    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    with open(dest_path, 'w') as wf:
        wf.write(template)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    if not os.path.exists(dest_dir_path):    
        os.mkdir(dest_dir_path)
        
    content_dir_listing = os.listdir(dir_path_content)
    for path in content_dir_listing:
        abs_source_path = os.path.join(dir_path_content, path)
        abs_dest_path = os.path.join(dest_dir_path, path)
        if os.path.isfile(abs_source_path):
            stem_path = pathlib.Path(path).stem
            generate_page(abs_source_path, template_path, os.path.join(dest_dir_path, f"{stem_path}.html"), basepath)
        else:
            generate_pages_recursive(abs_source_path, template_path, abs_dest_path, basepath)

    content_dir_listing = os.listdir(dir_path_content)
    
    
def main():
    if len(sys.argv) > 0:
        basepath = sys.argv[1]
    else:
        basepath = "/"
    replace_from_directory("static", "docs")
    generate_pages_recursive("content", "template.html", "docs", basepath)

    
main()

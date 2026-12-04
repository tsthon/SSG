import os, shutil
from website import copy_static, generate_page, generate_pages_recursive

public = "/home/emif/SSG/public"
static = "/home/emif/SSG/static"

def main():
    if os.path.exists(public):
        shutil.rmtree(public)
    os.mkdir(public)
    copy_static(static, public)
    generate_pages_recursive("content", "template.html", "public")

main()
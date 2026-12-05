import sys
import os, shutil
from website import copy_static, generate_pages_recursive

docs = "docs"
static = "static"

basepath = "/"
if len(sys.argv) > 1:
    basepath = sys.argv[1]

def main():
    if os.path.exists(docs):
        shutil.rmtree(docs)
    os.mkdir(docs)
    copy_static(static, docs)
    generate_pages_recursive("content", "template.html", "docs", basepath)

main()
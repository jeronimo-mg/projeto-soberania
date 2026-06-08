import zipfile
import re
import os

docx_path = r"H:\documents\pessoal\projetos\soberania\artigo\manuscrito_v3.docx"
temp_xml_path = "temp_doc.xml"

# Extract document.xml
with zipfile.ZipFile(docx_path, 'r') as zip_ref:
    with open(temp_xml_path, 'wb') as f:
        f.write(zip_ref.read('word/document.xml'))

with open(temp_xml_path, 'r', encoding='utf-8') as f:
    xml_content = f.read()

# Make a backup of the original docx just in case
import shutil
shutil.copyfile(docx_path, docx_path + ".backup")

def replace_text(old_text, new_text, xml):
    # This is tricky because old_text might be split across multiple <w:t> tags.
    # To be safe, we replace only known small strings or use a smarter approach.
    pass


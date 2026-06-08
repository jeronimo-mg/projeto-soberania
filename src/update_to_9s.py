import docx
import os

# 1. Update MD
md_path = r"H:\documents\pessoal\projetos\soberania\artigo\manuscrito_v3.md"
with open(md_path, 'r', encoding='utf-8') as f:
    md_text = f.read()

reps = {
    "inegociável de 10,0 segundos": "inegociável de 9,0 segundos",
    "Transmissão do Payload (~1,5s)": "Transmissão do Payload (~0,5s)",
    "10 nós em 100 segundos": "10 nós em 90 segundos",
    "emissão de 10 segundos": "emissão de 9 segundos",
    "em exatos 100,0 segundos": "em exatos 90,0 segundos",
    "TDMA de 100 segundos": "TDMA de 90 segundos",
    "ritmo real de 10,0s": "ritmo real de 9,0s",
    "nominal de 10,0 segundos": "nominal de 9,0 segundos"
}

for k, v in reps.items():
    md_text = md_text.replace(k, v)

with open(md_path, 'w', encoding='utf-8') as f:
    f.write(md_text)

# 2. Update DOCX
docx_path = r"H:\documents\pessoal\projetos\soberania\artigo\manuscrito_v3.docx"
doc = docx.Document(docx_path)
for p in doc.paragraphs:
    for k, v in reps.items():
        if k in p.text:
            p.text = p.text.replace(k, v)
            
doc.save(docx_path)
print("Files updated successfully to 9.0s")

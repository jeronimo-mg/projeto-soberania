import os

md_path = r"H:\documents\pessoal\projetos\soberania\artigo\manuscrito_v3.md"

with open(md_path, 'r', encoding='utf-8') as f:
    md_content = f.read()

replacements = {
    "inegociável de 8,0 segundos.": "inegociável de 10,0 segundos.",
    "em exatos 80,0 segundos": "em exatos 100,0 segundos",
    "em 80 segundos": "em 100 segundos",
    "emissão de 8 segundos": "emissão de 10 segundos",
    "janela temporal nominal de 8,0 segundos": "janela temporal nominal de 10,0 segundos"
}

for old, new in replacements.items():
    md_content = md_content.replace(old, new)

with open(md_path, 'w', encoding='utf-8') as f:
    f.write(md_content)

print("MD atualizado com sucesso!")

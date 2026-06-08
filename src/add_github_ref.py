import docx

doc_path = r"H:\documents\pessoal\projetos\soberania\artigo\manuscrito_v3.docx"
doc = docx.Document(doc_path)

# 1. Metodologia: Add GitHub citation
for p in doc.paragraphs:
    if "A metodologia perpassou o desenvolvimento iterativo" in p.text:
        # Avoid duplicating if already added
        if "repositório institucional" not in p.text and "repositório do projeto" not in p.text:
            p.text = p.text.replace(
                "A metodologia perpassou o desenvolvimento iterativo de um protótipo em linguagem Python (versão 3.12), utilizando as primitivas criptográficas da biblioteca cryptography v42.0. A pesquisa adotou",
                "A metodologia perpassou o desenvolvimento iterativo de um protótipo em linguagem Python (versão 3.12), utilizando as primitivas criptográficas da biblioteca cryptography v42.0. O código-fonte integral do protocolo NTSM, bem como os logs comprobatórios e as métricas brutas das simulações computacionais, encontram-se versionados e integralmente disponíveis no repositório do projeto (GOMES, 2026). A pesquisa adotou"
            )

# 2. Bibliography: Add GitHub reference
# Find the reference section
found_ref_heading = False
for i, p in enumerate(doc.paragraphs):
    if p.text.strip() == "REFERÊNCIAS BIBLIOGRÁFICAS":
        found_ref_heading = True
        continue
    
    if found_ref_heading and "BRASIL. Marinha do Brasil. Plano Estratégico" in p.text:
        # Insert after this paragraph
        new_p = p.insert_paragraph_before("GOMES, J. M. Projeto Soberania: Naval Tactical Secure Mesh (NTSM). Repositório de código-fonte. GitHub, 2026. Disponível em: https://github.com/jeronimo-mg/projeto-soberania. Acesso em: 08 jun. 2026.", style='BodyText')
        break

doc.save(doc_path)
print("DOCX updated with GitHub references successfully!")

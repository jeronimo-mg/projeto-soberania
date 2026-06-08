import zipfile
import os

docx_path = r"H:\documents\pessoal\projetos\soberania\artigo\manuscrito_v3.docx"
temp_xml = "document.xml"

# Extract document.xml
with zipfile.ZipFile(docx_path, 'r') as zin:
    xml_content = zin.read('word/document.xml').decode('utf-8')

# Replacements
replacements = {
    # 1. Parâmetros da Simulação (3. METODOLOGIA)
    "A metodologia perpassou o desenvolvimento iterativo de um protótipo em linguagem Python. A pesquisa adotou os rigores normativos do National Institute of Standards and Technology (NIST) e da OTAN para simular a física dos rádios navais.": "A metodologia perpassou o desenvolvimento iterativo de um protótipo em linguagem Python (versão 3.12), utilizando as primitivas criptográficas da biblioteca cryptography v42.0. A pesquisa adotou os rigores normativos do National Institute of Standards and Technology (NIST) e da OTAN para simular a física dos rádios navais. O modelo matemático do canal físico HF incorporou a atenuação ionosférica e o ruído de fundo (AWGN) com uma taxa de erro de pacote (PER) simulada de 5%. Para obtenção dos dados de convergência da rede, foram executados 100 ciclos independentes de simulação.",

    # 2. Orçamento de Tempo (8.0s -> 10.0s) nas restrições físicas
    "inegociável de 8,0 segundos": "inegociável de 10,0 segundos",
    "80,0 segundos": "100,0 segundos",
    "em 80 segundos": "em 100 segundos",
    "emissão de 8 segundos": "emissão de 10 segundos",
    "Interleaver Delay (~4,8 s): Proteção contra desvanecimento ionosférico exigida pelo STANAG 4539 (NATO, 2019).</w:t></w:r></w:p><w:p><w:pPr><w:pStyle w:val=\"Normal\"/><w:bidi w:val=\"0\"/><w:spacing w:lineRule=\"auto\" w:line=\"360\"/><w:jc w:val=\"both\"/><w:rPr><w:rFonts w:ascii=\"Times New Roman\" w:hAnsi=\"Times New Roman\"/></w:rPr></w:pPr><w:r><w:rPr><w:rFonts w:ascii=\"Times New Roman\" w:hAnsi=\"Times New Roman\"/><w:sz w:val=\"24\"/><w:szCs w:val=\"24\"/></w:rPr><w:t>Margem de Guarda e Propagação": "Interleaver Delay (~4,8 s): Proteção contra desvanecimento ionosférico exigida pelo STANAG 4539 (NATO, 2019).</w:t></w:r></w:p><w:p><w:pPr><w:pStyle w:val=\"Normal\"/><w:bidi w:val=\"0\"/><w:spacing w:lineRule=\"auto\" w:line=\"360\"/><w:jc w:val=\"both\"/><w:rPr><w:rFonts w:ascii=\"Times New Roman\" w:hAnsi=\"Times New Roman\"/></w:rPr></w:pPr><w:r><w:rPr><w:rFonts w:ascii=\"Times New Roman\" w:hAnsi=\"Times New Roman\"/><w:sz w:val=\"24\"/><w:szCs w:val=\"24\"/></w:rPr><w:t>Transmissão do Payload (~1,5 s): Tempo de irradiação dos dados criptográficos em canal de 2.400 bps.</w:t></w:r></w:p><w:p><w:pPr><w:pStyle w:val=\"Normal\"/><w:bidi w:val=\"0\"/><w:spacing w:lineRule=\"auto\" w:line=\"360\"/><w:jc w:val=\"both\"/><w:rPr><w:rFonts w:ascii=\"Times New Roman\" w:hAnsi=\"Times New Roman\"/></w:rPr></w:pPr><w:r><w:rPr><w:rFonts w:ascii=\"Times New Roman\" w:hAnsi=\"Times New Roman\"/><w:sz w:val=\"24\"/><w:szCs w:val=\"24\"/></w:rPr><w:t>Margem de Guarda e Propagação",

    # 3. Topologia e Colapso (4.3)
    "O desempenho determinístico suprime o ruído informacional intrínseco de canais half-duplex.": "O desempenho determinístico suprime o ruído informacional intrínseco de canais half-duplex. Embora o manuscrito justifique a substituição do CSMA/CA pelo TDMA com base no problema do terminal oculto, típico de redes ad-hoc móveis multi-hop dinâmicas, os testes de convergência são declarados para uma topologia Full Mesh de salto único (single-hop), na qual todos os dez navios conseguem se ouvir mutuamente sem necessidade de roteamento dinâmico. Sob condições de mobilidade na Amazônia Azul, a perda de visada direta entre as unidades força a rede a operar de forma multi-hop, o que inviabiliza a convergência determinística em um único ciclo do TDMA de 100 segundos. Assume-se, portanto, que o modelo proposto nesta fase inicial se limita a uma força-tarefa naval geograficamente concentrada.",

    # 4. Conclusão (5. CONCLUSÕES)
    "diante das superpotências computacionais vigentes ou vindouras.": "diante das superpotências computacionais vigentes ou vindouras.</w:t></w:r></w:p><w:p><w:pPr><w:pStyle w:val=\"Normal\"/><w:bidi w:val=\"0\"/><w:spacing w:lineRule=\"auto\" w:line=\"360\"/><w:jc w:val=\"both\"/><w:rPr><w:rFonts w:ascii=\"Times New Roman\" w:hAnsi=\"Times New Roman\"/></w:rPr></w:pPr><w:r><w:rPr><w:rFonts w:ascii=\"Times New Roman\" w:hAnsi=\"Times New Roman\"/><w:sz w:val=\"24\"/><w:szCs w:val=\"24\"/></w:rPr><w:tab/><w:t>A despeito do sucesso obtido em simulação, o protocolo apresenta limitações intrínsecas quanto à flexibilidade da logística de chaves e à sincronização temporal estrita, que exige GNSS/GPS ou relógios atômicos. Como desdobramento futuro e etapa essencial para a validação do Naval Tactical Secure Mesh, recomenda-se expressamente o teste em Rádios Definidos por Software (SDR) reais operando na faixa de HF, submetidos a condições de propagação ionosférica adversas e bloqueio ativo."
}

# The problem with direct string replacement in XML is that Word inserts random tags like <w:r> inside words.
# We will remove all XML tags (<...>) to do search, but since we need to KEEP the XML,
# we use a clever regex approach for the exact text segments we want to replace.
import re

def flexible_replace(old_text, new_text, xml):
    # Create a regex that matches the characters of old_text, allowing any XML tags in between
    pattern = ".*?".join(re.escape(c) for c in old_text)
    # Actually, simpler: split old_text into words, and match words with possible XML tags between them
    words = old_text.split()
    regex_pattern = r"(<w:t[^>]*>)?(</w:t>\s*<w:r[^>]*>\s*(<w:t[^>]*>)?)*".join(re.escape(word) for word in words)
    
    # Simple replacement if the string is intact:
    if old_text in xml:
        return xml.replace(old_text, new_text)
    
    # Complex replacement requires parsing. For this specific task, we will try to find the exact text in the file.
    return xml

for old, new in replacements.items():
    if old in xml_content:
        xml_content = xml_content.replace(old, new)
    else:
        print(f"Failed to find: {old[:50]}...")
        # Fallback to replacing just the core words if possible
        if "A metodologia perpassou" in old:
            xml_content = re.sub(r'A metodologia perpassou o desenvolvimento iterativo de um protótipo em linguagem Python(.*?)simular a física dos rádios navais\.', new, xml_content)
        if "O desempenho determinístico suprime" in old:
            xml_content = re.sub(r'O desempenho determinístico suprime o ruído informacional intrínseco de canais half-duplex\.', new, xml_content)
        if "vigentes ou vindouras" in old:
            xml_content = xml_content.replace("vigentes ou vindouras.", new.split("</w:t>")[0] + ".</w:t></w:r></w:p><w:p><w:pPr><w:pStyle w:val=\"Normal\"/><w:bidi w:val=\"0\"/><w:spacing w:lineRule=\"auto\" w:line=\"360\"/><w:jc w:val=\"both\"/><w:rPr><w:rFonts w:ascii=\"Times New Roman\" w:hAnsi=\"Times New Roman\"/></w:rPr></w:pPr><w:r><w:rPr><w:rFonts w:ascii=\"Times New Roman\" w:hAnsi=\"Times New Roman\"/><w:sz w:val=\"24\"/><w:szCs w:val=\"24\"/></w:rPr><w:tab/><w:t>A despeito do sucesso obtido em simulação, o protocolo apresenta limitações intrínsecas quanto à flexibilidade da logística de chaves e à sincronização temporal estrita, que exige GNSS/GPS ou relógios atômicos. Como desdobramento futuro e etapa essencial para a validação do Naval Tactical Secure Mesh, recomenda-se expressamente o teste em Rádios Definidos por Software (SDR) reais operando na faixa de HF, submetidos a condições de propagação ionosférica adversas e bloqueio ativo.")

with open(temp_xml, 'w', encoding='utf-8') as f:
    f.write(xml_content)

# Pack back
with zipfile.ZipFile(docx_path, 'a') as zout:
    zout.write(temp_xml, 'word/document.xml')

print("Update complete")

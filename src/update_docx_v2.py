import docx

doc_path = r"H:\documents\pessoal\projetos\soberania\artigo\manuscrito_v3.docx"
doc = docx.Document(doc_path)

# 1. Metodologia: Find paragraph with "A metodologia perpassou"
for p in doc.paragraphs:
    if "A metodologia perpassou" in p.text:
        p.text = "A metodologia perpassou o desenvolvimento iterativo de um protótipo em linguagem Python (versão 3.12), utilizando as primitivas criptográficas da biblioteca cryptography v42.0. A pesquisa adotou os rigores normativos do National Institute of Standards and Technology (NIST) e da OTAN para simular a física dos rádios navais. O modelo matemático do canal físico HF incorporou a atenuação ionosférica e o ruído de fundo (AWGN) com uma taxa de erro de pacote (PER) simulada de 5%. Para obtenção dos dados de convergência da rede, foram executados 100 ciclos independentes de simulação."

# 2. Orçamento de Tempo: Find paragraphs with "8,0 segundos" and change to 10,0 segundos
for p in doc.paragraphs:
    if "inegociável de 8,0 segundos" in p.text:
        p.text = p.text.replace("inegociável de 8,0 segundos", "inegociável de 10,0 segundos")
    if "em exatos 80,0 segundos" in p.text:
        p.text = p.text.replace("em exatos 80,0 segundos", "em exatos 100,0 segundos")
    if "em 80 segundos" in p.text:
        p.text = p.text.replace("em 80 segundos", "em 100 segundos")
    if "emissão de 8 segundos" in p.text:
        p.text = p.text.replace("emissão de 8 segundos", "emissão de 10 segundos")
        
# 3. Add payload transmission to the list in section 3.3
found_interleaver = False
for i, p in enumerate(doc.paragraphs):
    if "Interleaver Delay" in p.text and "(~4,8" in p.text:
        # We need to insert a new paragraph after this one.
        # It's tricky in python-docx, so let's modify the text of the next paragraph if it's "Margem de Guarda"
        if "Margem de Guarda" in doc.paragraphs[i+1].text:
            new_p = p.insert_paragraph_before("Transmissão do Payload (~1,5s): Tempo de irradiação dos dados criptográficos em canal de 2.400 bps.", style='Normal')
            break

# 4. Topologia e Colapso (4.3)
for p in doc.paragraphs:
    if "O desempenho determinístico suprime o ruído informacional intrínseco de canais half-duplex" in p.text:
        p.text = "O desempenho determinístico suprime o ruído informacional intrínseco de canais half-duplex e atesta a maturidade tática do protocolo. Enquanto o manuscrito justifica a substituição do CSMA/CA pelo TDMA com base no problema do terminal oculto, típico de redes ad-hoc móveis multi-hop dinâmicas, os testes de convergência são declarados para uma topologia Full Mesh de salto único (single-hop), na qual todos os dez navios conseguem se ouvir mutuamente sem necessidade de roteamento dinâmico. Sob condições de mobilidade na Amazônia Azul, a perda de visada direta entre as unidades força a rede a operar de forma multi-hop, o que inviabiliza a convergência determinística em um único ciclo do TDMA de 100 segundos. Assume-se, portanto, que o modelo proposto nesta fase inicial se limita a uma força-tarefa naval geograficamente concentrada."
        
# 5. Conclusão (5. CONCLUSÕES)
for p in doc.paragraphs:
    if "diante das superpotências computacionais vigentes ou vindouras." in p.text:
        p.text = p.text + "\n\nA despeito do sucesso obtido em simulação, o protocolo apresenta limitações intrínsecas quanto à flexibilidade da logística de chaves e à sincronização temporal estrita, que exige GNSS/GPS ou relógios atômicos. Como desdobramento futuro e etapa essencial para a validação do Naval Tactical Secure Mesh, recomenda-se expressamente o teste em Rádios Definidos por Software (SDR) reais operando na faixa de HF, submetidos a condições de propagação ionosférica adversas e bloqueio ativo."

doc.save(doc_path)
print("DOCX atualizado com sucesso usando python-docx!")

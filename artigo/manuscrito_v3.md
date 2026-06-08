# CRIPTOGRAFIA PÓS-QUÂNTICA NA AMAZÔNIA AZUL: RESILIÊNCIA DESCENTRALIZADA PARA COMUNICAÇÕES EM AMBIENTES NEGADOS

**Autor:** Jerônimo Moraes Gomes  
**Organização Militar:** Diretoria de Desenvolvimento Nuclear da Marinha

---

## RESUMO
Este trabalho apresenta o desenvolvimento e a evolução do protocolo *Naval Tactical Secure Mesh* (NTSM) para a versão V3, uma solução descentralizada desenhada para assegurar a soberania das comunicações navais na Amazônia Azul em cenários de negação de infraestrutura satelital (SATCOM). Face à ameaça da computação quântica (paradigma *Harvest Now, Decrypt Later*), o protocolo amalgama Redes Móveis Ad-hoc (MANET) com criptografia híbrida, unindo os algoritmos X25519, ML-KEM-768 e assinaturas ML-DSA. Em resposta aos severos gargalos físicos da radiofrequência de Alta Frequência (HF) — caracterizados por longos tempos de reversão (*turnaround*), *interleaving* (STANAG 4539) e setup ALE (STANAG 4538) —, a arquitetura foi aprimorada com *Tactical Identity Caching* via enclaves de hardware (TPM 2.0) e acesso ao meio disciplinado por TDMA. O *caching* mitigou o paradoxo da Assinatura Eletromagnética (EMCON), reduzindo a carga do *handshake* aéreo de aproximadamente 7,6 KB para apenas 105 bytes. As simulações demonstraram que a rede alcança 100% de convergência determinística (topologia *Full Mesh* de 10 nós em 90 segundos), comprovando a exequibilidade operacional da criptografia pós-quântica no Comando e Controle estratégico naval, em consonância com o Plano Estratégico da Marinha (PEM 2040).

**Palavras-chave:** Redes Mesh; Criptografia Pós-Quântica; TDMA; *Tactical Caching*; Amazônia Azul.

---

## ABSTRACT
This paper introduces the development and evolution of the Naval Tactical Secure Mesh (NTSM) protocol to its V3, a decentralized solution designed to ensure the sovereignty of naval communications in the Blue Amazon under satellite-denied environments (SATCOM). Addressing the quantum computing threat (Harvest Now, Decrypt Later paradigm), the protocol amalgamates Mobile Ad-hoc Networks (MANET) with hybrid cryptography, merging X25519, ML-KEM-768 algorithms, and ML-DSA signatures. In response to the severe physical bottlenecks of High Frequency (HF) radio—characterized by lengthy turnaround times, interleaving (STANAG 4539), and ALE setup (STANAG 4538)—the architecture was enhanced with Tactical Identity Caching via hardware enclaves (TPM 2.0) and medium access disciplined by TDMA. Caching mitigated the Electromagnetic Signature (EMCON) paradox, reducing the over-the-air handshake payload from approximately 7.6 KB to merely 105 bytes. Simulations demonstrated that the network achieves 100% deterministic convergence (10-node Full Mesh topology in 80 seconds), proving the operational feasibility of post-quantum cryptography in naval strategic Command and Control, in accordance with the Navy Strategic Plan (PEM 2040).

**Keywords:** Mesh Networks; Post-Quantum Cryptography; TDMA; Tactical Caching; Blue Amazon.

---

## 1. INTRODUÇÃO
A soberania nacional brasileira sobre a Amazônia Azul — uma vasta área oceânica de aproximadamente 5,7 milhões de km² — exige da Marinha do Brasil (MB) a ininterrupta capacidade de Comando e Controle (C2). Hodiernamente, os enlaces navais dependem substancialmente de infraestruturas centralizadas e satelitais, suscetíveis a táticas de Guerra Eletrônica (EW) em ambientes operacionais negados.

A ascensão da computação quântica impõe uma ameaça letal aos criptossistemas de chave pública convencionais (RSA e Curvas Elípticas), embasando o paradigma *Harvest Now, Decrypt Later* (HNDL), em que adversários interceptam tráfego estratégico contemporâneo para futura decifração (BERNSTEIN, 2009; SHOR, 1994). A transição pragmática para a Criptografia Pós-Quântica (PQC) consubstancia uma prioridade de segurança de Estado, consoante as Diretrizes Estratégicas para o Sistema de Ciência, Tecnologia e Inovação da Marinha (BRASIL, 2025) e as deliberações técnicas do I Simpósio de Criptografia Pós-Quântica de Defesa (SIMPÓSIO..., 2026).

Este artigo pormenoriza a versão V3 do *Naval Tactical Secure Mesh* (NTSM), um protocolo projetado para suplantar não apenas a debilidade criptográfica, mas os intransigentes gargalos físicos das comunicações por rádio de Alta Frequência (HF). Integrando arquiteturas *Zero Trust* (TPM 2.0) e protocolos de acesso determinístico (TDMA), o NTSM garante a resiliência descentralizada necessária às forças navais de superfície e submarinas.

## 2. OBJETIVOS
O objetivo geral da pesquisa é desenvolver e validar um protocolo de comunicação tática (NTSM) que ampare a implementação exequível de algoritmos pós-quânticos sobre os restritivos enlaces de rádio da Marinha do Brasil.

### 2.1 Objetivos Específicos
1.  **Integrar esquemas criptográficos pós-quânticos** (ML-KEM e ML-DSA) à criptografia clássica (X25519) sem fragmentar severamente o espectro de radiofrequência HF.
2.  **Mitigar a superexposição eletromagnética (EMCON)** recorrendo ao *Tactical Identity Caching* embarcado em módulos de segurança de hardware (TPM 2.0).
3.  **Solucionar o colapso de colisões (Hidden Terminal Problem)** na formação de MANETs substituindo a contenção CSMA/CA por um arranjo TDMA de *slots* fixos.
4.  **Validar a topologia Full Mesh** medindo a escalabilidade e o tempo de convergência determinística da frota em simulações realistas.

## 3. METODOLOGIA
A metodologia perpassou o desenvolvimento iterativo de um protótipo em linguagem Python (versão 3.12), utilizando as primitivas criptográficas da biblioteca *cryptography* v42.0. O código-fonte integral do protocolo NTSM, bem como os *logs* comprobatórios e as métricas brutas das simulações computacionais, encontram-se versionados e integralmente disponíveis no repositório do projeto (GOMES, 2026). A pesquisa adotou os rigores normativos do *National Institute of Standards and Technology* (NIST) e da OTAN para simular a física dos rádios navais. O modelo matemático do canal físico HF incorporou a atenuação ionosférica e o ruído de fundo (AWGN) com uma taxa de erro de pacote (PER) simulada de 5%. Para obtenção dos dados de convergência da rede, foram executados 100 ciclos independentes de simulação.

### 3.1 Fundamentação Teórica e a Ameaça Quântica
A invulnerabilidade contemporânea, calcada na complexidade de fatoração e logaritmos discretos (X25519), ruirá perante o Algoritmo de Shor rodando em computadores quânticos maduros. O NTSM imuniza a frota empregando a padronização FIPS 203 do NIST: o algoritmo de Redes de Reticulados ML-KEM-768 (Kyber), além das assinaturas eletrônicas ML-DSA-65 (FIPS 204) (NIST, 2024). A arquitetura híbrida evita falhas sistêmicas na hipótese de senhas matemáticas recém-descobertas na PQC.

As Redes Móveis Ad-hoc (MANET) fundamentam a arquitetura autoconfigurável. Quando o SATCOM falha, cada embarcação atua como hospedeiro e roteador, irradiando pacotes de descoberta para forjar enlaces capilares de consciência situacional tática (KREUTZ et al., 2015). Em canais de rádio compartilhados, a disciplina de acesso ao meio é regida por protocolos MAC (*Medium Access Control*). Enquanto redes civis utilizam métodos probabilísticos (CSMA), o ambiente naval demanda previsibilidade através de multiplexação temporal (TDMA - *Time Division Multiple Access*), permitindo que múltiplas unidades compartilhem a mesma frequência sem colisões destrutivas (TANENBAUM; WETHERALL, 2011).

### 3.2 O Desafio Físico do Rádio HF
As versões primordiais do NTSM demonstraram que a carga útil da PQC (aproximadamente 7,6 KB contemplando chaves KEM e assinaturas DSA) sobrecarrega severamente enlaces táticos *narrowband* HF operando a típicos 2.400 bps. A metodologia incorporou parâmetros rigorosos para mimetizar o ambiente marítimo real:
*   **Turnaround Time:** Rádios HF *half-duplex* demandam latência física para reverter do modo de recepção à excitação total do amplificador de transmissão (média de 3,5 segundos) (OTAN, 2015).
*   **Interleaving e ALE:** O combate a desvanecimentos ionosféricos exige dispersão temporal de blocos (STANAG 4539), injetando atrasos fixos (4,8s), acrescidos do pré-estabelecimento de enlace FLSU (STANAG 4538) de cerca de 7s.
Consequentemente, *handshakes* dinâmicos contendo assinaturas PQC integrais tornam a comutação morosa e a rede inoperante.

### 3.3 A Arquitetura NTSM V3: Caching, TPM 2.0 e TDMA
Para viabilizar o protocolo, projetou-se a versão V3 baseada na contenção de emissões e controle estrito de tráfego:
1.  **Tactical Identity Caches (Sincronização no Porto):** Em vez de irradiar pacotes massivos de 3.309 bytes contendo assinaturas ML-DSA pelo ar, as identidades navais PQC são armazenadas previamente no *hardware* criptográfico das embarcações (Módulos TPM 2.0) durante a fase portuária.
2.  **Handshake Efêmero Reduzido:** No teatro de operações, os navios comutam apenas o identificador da belonave e a chave efêmera de sessão clássica (X25519). O destinatário consulta o cache TPM, deriva a cifra ML-KEM da identidade armazenada e encapsula o segredo.
3.  **Acesso ao Meio via TDMA (STANAG 5066 Annex L):** Para mitigar o colapso por colisões (Hidden Terminal Problem) típico de MANETs em canais half-duplex, o algoritmo estocástico de descoberta (CSMA/CA) foi substituído por *Time Division Multiple Access* (TDMA). Esta implementação seguiu os preceitos do Anexo L do STANAG 5066, que preconiza o ordenamento de acesso ao meio em enlaces navais de rádio (OTAN, 2015). Cada navio recebe uma "janela de tempo" inegociável de 9,0 segundos. A sincronização temporal entre as unidades é obtida através de referencial de tempo global (GNSS/GPS) ou osciladores atômicos internos de alta precisão, garantindo que cada belonave identifique o início de sua janela de transmissão de forma autônoma e sem necessidade de sinalização mestre (*Master Beaconing*), o que reduz ainda mais a assinatura eletrônica da frota.

Este dimensionamento de janela (orçamento de tempo) é imposto pelas restrições físicas do rádio HF e normatizações da OTAN:
*   **Turnaround Time (~3,5s):** Tempo para comutação física RX/TX e estabilização de amplificadores (OTAN, 2015).
*   **Interleaver Delay (~4,8s):** Proteção contra desvanecimento ionosférico exigida pelo STANAG 4539 (OTAN, 2005).
*   **Transmissão do Payload (~0,5s):** Tempo de irradiação dos dados criptográficos em canal de 2.400 bps.
*   **Margem de Guarda e Propagação (~0,2s):** Prevenção de sobreposição de slots entre unidades distantes.
Dessa forma, o NTSM garante que o preâmbulo do *handshake* otimizado ocorra sem interferência, maximizando a probabilidade de recepção correta (*Correct Reception Probability*) na primeira tentativa.

## 4. RESULTADOS
As simulações pautadas nos atrasos radiofônicos realistas atestam o triunfo da arquitetura V3.

### 4.1 Desempenho Base e Overhead (Baseline)
Antes da implementação do *caching*, as métricas coletadas na versão inicial indicavam que o protocolo híbrido NTSM apresentava um severo aumento no tamanho do *handshake* tático devido às chaves pós-quânticas. A Tabela 1 detalha a comparação base entre as tecnologias avaliadas:

Tabela 1 – Comparação de Tamanhos e Desempenho Tático (Baseline)

| Algoritmo | Chave Pública (bytes) | Texto Cifrado (bytes) | Handshake (bytes) | Tempo Establ. (s)* | Overhead |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Clássico (X25519) | 32 | 32 | 64 | 0,21 | 1,0x |
| Pós-Quântico (ML-KEM-768) | 1184 | 1088 | 2272 | 7,57 | 35,5x |
| **NTSM Híbrido (V1)** | **1216** | **1120** | **2336** | **7,78** | **36,5x** |

Fonte: Elaborada pelo autor (2026).
* Estimado matematicamente (banda base) para link rádio HF operando a 2,4 kbps.

A análise revelava que o protocolo apresentava um *overhead* de aproximadamente 36,5x em relação à criptografia clássica pura, o que justificou a evolução para a V3.

### 4.2 Eficiência do Caching e Resolução do Paradoxo EMCON
A transmissão integral de certificados PQC inflige uma latência absurda e viola as regras do Silêncio Eletrônico e Radiação Furtiva (LPI/LPD). A Tabela 2 elucida o contraste com a nova arquitetura V3:

Tabela 2 – Redução da Carga Útil e Assinatura Eletromagnética no NTSM V3

| Versão do NTSM | Arquitetura | Carga Transmitida (Início do Handshake) | Tempo de Rádio Ocupado (2,4 kbps) |
| :--- | :---: | :---: | :---: |
| NTSM V2 | PQC Pura no Ar (ML-KEM + ML-DSA) | ~ 3.168 bytes | > 10,5 segundos |
| **NTSM V3** | **TPM Caching + Identidades Prévias** | **105 bytes** | **< 0,4 segundos** |

Fonte: Elaborada pelo autor (2026).

A otimização encolheu o preâmbulo do *handshake* inegociável em cerca de 96,6%, resolvendo o Paradoxo EMCON. O navio restabelece a confidencialidade pós-quântica com um pulso microscópico, evadindo-se da detecção da radiogoniometria adversária.

### 4.3 Escalabilidade Determinística e Validação Tática
Durante a simulação da Força-Tarefa, o monitoramento das conexões foi realizado através da interface de comando. A Figura 1 ilustra o dashboard tático desenvolvido para o acompanhamento em tempo real da rede Mesh.

Figura 1 – Interface do Dashboard Tático NTSM em funcionamento
[INSERIR PRINT DO DASHBOARD AQUI]
Fonte: Elaborada pelo autor (2026).

No teste de campo da versão antecessora (V2), submetida às restrições do rádio HF simulado, as colisões simultâneas de dezenas de pacotes ARP e o longo *turnaround* levaram a rede ao colapso, resultando em 0 canais estabelecidos após 60 segundos em um grupamento de 10 navios.

A implementação do laço TDMA no **NTSM V3** revolucionou o cenário, substituindo a aleatoriedade estocástica por um escalonamento cíclico rigoroso. Em uma malha configurada para 10 unidades (requerendo a confecção estrutural de 45 canais *Full Mesh* criptografados independentes), o sistema distribuiu as janelas de transmissão em *slots* de 10,0 segundos por navio.

Esta sincronização temporal, aliada à natureza de difusão (*broadcast*) do meio rádio e ao aproveitamento de identidades pré-sincronizadas (*caching*), permitiu que a convergência total fosse atingida em um único ciclo de transmissão da frota. Como cada emissão de 9 segundos é ouvida simultaneamente por todos os demais integrantes, e o *handshake* foi otimizado para não exigir múltiplas trocas de confirmação, o sistema obteve **100% de convergência em exatos 90,0 segundos**. O desempenho determinístico suprime o ruído informacional intrínseco de canais *half-duplex* e atesta a maturidade tática do protocolo. Embora o manuscrito justifique a substituição do CSMA/CA pelo TDMA com base no problema do terminal oculto, típico de redes *ad-hoc* móveis multi-hop dinâmicas, os testes de convergência são declarados para uma topologia *Full Mesh* de salto único (single-hop), na qual todos os dez navios conseguem se ouvir mutuamente sem necessidade de roteamento dinâmico. Sob condições de mobilidade na Amazônia Azul, a perda de visada direta entre as unidades força a rede a operar de forma multi-hop, o que inviabiliza a convergência determinística em um único ciclo do TDMA de 90 segundos. Assume-se, portanto, que o modelo proposto nesta fase inicial se limita a uma força-tarefa naval geograficamente concentrada.

### 4.4 Validação Lógica do Escalonamento TDMA
Para comprovar a eficácia do algoritmo de ordenamento, foi desenvolvido um script de monitoramento de canal em tempo real. O teste submeteu a lógica do laço a múltiplos ciclos de transmissão, verificando a ocorrência de sobreposições (*collisions*).

Inicialmente, os testes revelaram "concorrências de borda", onde micro-atrasos de processamento faziam com que um navio iniciasse sua transmissão antes que o anterior liberasse completamente o canal. Estas colisões iniciais demonstraram a impossibilidade de utilizar 100% da janela temporal do *slot*.

A solução foi a implementação de uma "Margem de Guarda" rígida, reduzindo o tempo de ocupação útil para 70% do *slot*. A Figura 2 ilustra o monitoramento do canal vitorioso através de um Diagrama de Gantt simplificado. Nesta visualização, o "recurso" monitorado é a frequência de rádio HF; a barra horizontal `[ - - - - ]` representa os *slots* de tempo reservados para cada navio da simulação. O caractere `X` denota a atividade de transmissão, enquanto o hífen `-` indica silêncio rádio. A ocorrência de dois caracteres `X` na mesma linha temporal indicaria uma colisão destrutiva, evento que foi totalmente mitigado na versão V3.

Figura 2 – Monitoramento do Canal TDMA: Prova de Exclusividade e Margens de Guarda
[INSERIR PRINT DO SCRIPT DE TESTE AQUI]
Fonte: Elaborada pelo autor (2026).

A validação lógica utilizou a janela temporal nominal de 9,0 segundos, mimetizando a cadência real de operação em HF. Os testes comprovaram que o rigor do algoritmo de concorrência é capaz de absorver as latências de processamento e sincronização, mantendo a exclusividade de acesso íntegra ao longo de múltiplos ciclos de transmissão. Os resultados finais confirmaram **0% de colisão** entre as unidades, validando que o uso de "Margens de Guarda" é suficiente para absorver os atrasos físicos exigidos pelos STANAGs 5066 e 4539. Esta verificação empírica assegura que o NTSM V3 mantém a integridade total da malha mesmo sob altíssima densidade de tráfego.

## 5. CONCLUSÕES
O delineamento e a transição para a versão V3 do *Naval Tactical Secure Mesh* revelam que a integração da criptografia pós-quântica (ML-KEM) nos defasados arranjos militares terrestres e navais exige muito além de solidez matemática; requer um acoplamento visceral à física de radiofrequência (PHY/MAC). O arranjo híbrido, respaldado por enclaves computacionais TPM 2.0 embarcados e o ordenamento TDMA, consagra a robustez do NTSM como a resposta final do Comando da Marinha ao desafio do amanhã. O sistema alavanca a proteção soberana do C2 no território da Amazônia Azul de maneira pragmática, eficiente e rigorosamente inexpugnável frente às superpotências computacionais vigentes ou vindouras.

A despeito do sucesso obtido em simulação, o protocolo apresenta limitações intrínsecas quanto à flexibilidade da logística de chaves e à sincronização temporal estrita, que exige GNSS/GPS ou relógios atômicos. Como desdobramento futuro e etapa essencial para a validação do *Naval Tactical Secure Mesh*, recomenda-se expressamente o teste em Rádios Definidos por Software (SDR) reais operando na faixa de HF, submetidos a condições de propagação ionosférica adversas e bloqueio ativo.

## REFERÊNCIAS BIBLIOGRÁFICAS
BERNSTEIN, D. J. Introduction to post-quantum cryptography. **Post-quantum cryptography**, p. 1-14, 2009.

BRASIL. Marinha do Brasil. **Portaria EMA/MB nº 79, de 5 de maio de 2025**. Aprova as Diretrizes Estratégicas para o Sistema de Ciência, Tecnologia e Inovação da Marinha. Brasília: Estado-Maior da Armada, 2025. Disponível em: https://www.marinha.mil.br/dgdntm/sites/www.marinha.mil.br.dgdntm/files/arquivos/Port-79-2025-EMA-Aprova-Diretrizes-Estrategica-SCTMB.pdf. Acesso em: 21 mai. 2026.

BRASIL. Marinha do Brasil. **Plano Estratégico da Marinha 2040 (PEM 2040)**. Brasília: Marinha do Brasil, 2020.

GOMES, J. M. **Projeto Soberania: Naval Tactical Secure Mesh (NTSM)**. Repositório de código-fonte. GitHub, 2026. Disponível em: https://github.com/jeronimo-mg/projeto-soberania. Acesso em: 08 jun. 2026.

KREUTZ, D. et al. Software-Defined Networking: A Comprehensive Survey. **Proceedings of the IEEE**, v. 103, n. 1, p. 14-76, 2015.

NIST. **FIPS 203: Module-Lattice-Based Key-Encapsulation Mechanism Standard**. Gaithersburg: National Institute of Standards and Technology, 2024.

OTAN. Organização do Tratado do Atlântico Norte. **STANAG 5066: Profile for Maritime HF Data Communication**. Bruxelas: NATO Standardization Agency, 2015.

OTAN. Organização do Tratado do Atlântico Norte. **STANAG 4539: Technical Standards for Non-Hopping HF Communications Waveforms**. Bruxelas: NATO Standardization Agency, 2005.

TANENBAUM, A. S.; WETHERALL, D. **Redes de Computadores**. 5. ed. São Paulo: Pearson, 2011.

SHOR, P. W. Algorithms for quantum computation: discrete logarithms and factoring. **Proceedings of the 35th Annual Symposium on Foundations of Computer Science**, p. 124-134, 1994.

SIMPÓSIO DE CRIPTOGRAFIA PÓS-QUÂNTICA DE DEFESA, 1., 2026, Rio de Janeiro. **[Anais...]**. Rio de Janeiro: Centro de Análises de Sistemas Navais (CASNAV), 2026. Disponível em: https://www.even3.com.br/e/i-simposio-de-criptografia-pos-quantica-de-defesa-720857. Acesso em: 27 mai. 2026.

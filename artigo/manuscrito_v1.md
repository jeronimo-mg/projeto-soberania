# CRIPTOGRAFIA PÓS-QUÂNTICA NA AMAZÔNIA AZUL: RESILIÊNCIA DESCENTRALIZADA PARA COMUNICAÇÕES EM AMBIENTES NEGADOS

**Autor:** Jerônimo Moraes Gomes  
**Organização Militar:** Diretoria de Desenvolvimento Nuclear da Marinha

---

## RESUMO
Este trabalho apresenta o desenvolvimento e a validação do protocolo *Naval Tactical Secure Mesh* (NTSM), uma solução de comunicação descentralizada e resiliente projetada para garantir a soberania das comunicações navais na Amazônia Azul em cenários de negação de infraestrutura satelital. O protocolo integra uma rede móvel *ad-hoc* (MANET) autoconfigurável com um esquema de criptografia híbrida que combina algoritmos clássicos (X25519) e pós-quânticos (ML-KEM-768), antecipando-se à ameaça da computação quântica ao sigilo de dados estratégicos. Através de simulações de uma Força-Tarefa composta por múltiplas unidades, demonstrou-se a viabilidade técnica da solução em links de baixa largura de banda (HF), apresentando um *overhead* de 36,5x no estabelecimento de chaves em troca de uma garantia de segurança decenal. Os resultados validam o NTSM como uma ferramenta disruptiva para o Comando e Controle (C2) e para a independência tecnológica nacional, em estrito alinhamento com os objetivos do Plano Estratégico da Marinha (PEM 2040).

**Palavras-chave:** Redes Mesh; Criptografia Pós-Quântica; Soberania Tecnológica; Amazônia Azul; MANET.

---

## ABSTRACT
This paper introduces the development and validation of the Naval Tactical Secure Mesh (NTSM) protocol, a decentralized and resilient communication solution designed to ensure the sovereignty of naval communications in the Blue Amazon under satellite-denied environments. The protocol integrates a self-configuring Mobile Ad-hoc Network (MANET) with a hybrid cryptographic scheme combining classical (X25519) and post-quantum (ML-KEM-768) algorithms, proactively addressing the quantum computing threat to strategic data secrecy. Through simulations of a multi-unit Task Force, the technical feasibility of the solution was demonstrated over low-bandwidth (HF) links, showing a 36.5x overhead in key establishment in exchange for decadal security assurance. The results validate NTSM as a disruptive tool for Command and Control (C2) and national technological independence, strictly aligned with the goals of the Navy Strategic Plan (PEM 2040).

**Keywords:** Mesh Networks; Post-Quantum Cryptography; Technological Sovereignty; Blue Amazon; MANET.

---

## 1. INTRODUÇÃO
A soberania nacional brasileira sobre a Amazônia Azul — uma vasta área oceânica de aproximadamente 5,7 milhões de km² — depende intrinsecamente da capacidade da Marinha do Brasil (MB) em manter o Comando e Controle (C2) de suas forças em qualquer cenário. Atualmente, as comunicações navais baseiam-se fortemente em infraestruturas centralizadas, como satélites (SATCOM) e redes de longa distância, que são vulneráveis a táticas de guerra eletrônica, como o *jamming* (bloqueio de sinal), e ataques cibernéticos em ambientes contestados.

Adicionalmente, o advento da computação quântica introduz uma ameaça disruptiva: o paradigma *Harvest Now, Decrypt Later* (HNDL). Nesse cenário, agentes adversários podem interceptar e armazenar dados estratégicos criptografados hoje para decifrá-los no futuro próximo, quando computadores quânticos forem capazes de quebrar algoritmos clássicos como RSA e ECC (BERNSTEIN, 2009). Para uma força estratégica, o sigilo de dados deve ser garantido por décadas, tornando a migração para a Criptografia Pós-Quântica (PQC) uma necessidade de segurança nacional, conforme preconizado no Plano Estratégico da Marinha (PEM 2040) (BRASIL, 2020) e discutido como uma lacuna tecnológica crítica no I Simpósio de Criptografia Pós-Quântica de Defesa (SIMPÓSIO..., 2026).

Este trabalho apresenta o *Naval Tactical Secure Mesh* (NTSM), um protocolo de comunicação descentralizado que combina a resiliência das redes móveis *ad-hoc* (MANET) com a segurança de algoritmos pós-quânticos, visando assegurar a continuidade operacional e a soberania das comunicações navais em ambientes de alta negação.

## 2. OBJETIVOS
O objetivo geral deste trabalho é desenvolver e validar um protocolo de comunicação tática resiliente e resistente a ataques quânticos para emprego em forças-tarefa navais.

### 2.1 Objetivos Específicos
1.  **Desenvolver uma arquitetura de rede Mesh descentralizada** que permita a descoberta e comunicação entre unidades navais sem dependência de satélites ou bases terrestres.
2.  **Implementar um esquema de criptografia híbrida** que integre o algoritmo clássico X25519 com o mecanismo pós-quântico ML-KEM-768, garantindo segurança contra ameaças atuais e futuras.
3.  **Avaliar o impacto de desempenho** (latência e *bandwidth overhead*) do uso de chaves pós-quânticas em links de rádio de baixa velocidade típicos do ambiente marítimo.
4.  **Validar a solução através de simulações de cenários táticos**, demonstrando a troca de informações de consciência situacional entre múltiplas unidades sob condições de rede instável.

## 3. METODOLOGIA
A metodologia adotada consistiu no desenvolvimento de um protótipo funcional, denominado *Naval Tactical Secure Mesh* (NTSM), implementado em linguagem Python. A pesquisa seguiu as seguintes etapas:

### 3.1 Fundamentação Teórica
A construção de um protocolo seguro para o ambiente naval exige o entendimento de duas disciplinas críticas: as redes móveis ad-hoc e as novas diretrizes da criptografia pós-quântica.

As Redes Móveis Ad-hoc (MANET - *Mobile Ad-hoc Networks*) caracterizam-se pela ausência de infraestrutura centralizada (KREUTZ et al., 2015). Em um cenário naval, cada embarcação (nó) atua simultaneamente como hospedeiro e roteador, encaminhando pacotes de dados para outros nós. Essa característica de autorregeneração (*self-healing*) é vital na Amazônia Azul, onde a indisponibilidade temporária de satélites (SATCOM) — seja por falhas técnicas, condições meteorológicas adversas ou ataques de Guerra Eletrônica — pode comprometer a consciência situacional da Força-Tarefa.

A segurança das comunicações modernas baseia-se na dificuldade de resolver problemas matemáticos complexos, como a fatoração de grandes números primos (RSA) ou o cálculo de logaritmos discretos em curvas elípticas (ECC/X25519). O Algoritmo de Shor (SHOR, 1994), quando executado em um computador quântico suficientemente robusto, é capaz de quebrar esses sistemas em tempo polinomial.

Para mitigar essa ameaça, o *National Institute of Standards and Technology* (NIST, 2024) padronizou em 2024 o ML-KEM (anteriormente conhecido como Kyber), um mecanismo de encapsulamento de chaves baseado em Redes de Reticulados (*Lattice-based cryptography*). Os problemas de reticulados, como o *Learning With Errors* (LWE), são considerados resistentes a ataques quânticos e clássicos. O protocolo NTSM utiliza uma abordagem híbrida, combinando a maturidade do X25519 com a robustez do ML-KEM-768, garantindo que o sigilo estratégico perdure mesmo diante do paradigma *Harvest Now, Decrypt Later* (HNDL).

### 3.2 Arquitetura de Rede
Foi projetada uma rede móvel *ad-hoc* (MANET) descentralizada, simulando um ambiente de Força-Tarefa naval onde a infraestrutura de satélite é negada. O protocolo utiliza o conceito de *beaconing* via UDP para descoberta dinâmica de vizinhos e autorregeneração da topologia de rede, baseando-se em princípios de Redes Definidas por Software (SDN) para coordenação tática (KREUTZ et al., 2015).

### 3.3 Segurança Híbrida Pós-Quântica
Para garantir a soberania tecnológica a longo prazo, implementou-se um esquema de criptografia híbrida conforme as diretrizes para o Sistema de Ciência, Tecnologia e Inovação da Marinha (BRASIL, 2025):
1.  **Camada Clássica**: Troca de chaves Diffie-Hellman sobre Curvas Elípticas (X25519) para segurança imediata.
2.  **Camada Pós-Quântica**: Mecanismo de Encapsulamento de Chave (KEM) baseado no algoritmo ML-KEM-768 (Kyber), selecionado pelo *National Institute of Standards and Technology* (NIST, 2024) através do padrão FIPS 203 por sua resistência a ataques de computadores quânticos.
3.  **Derivação de Chave**: Fusão dos segredos através de uma função de derivação de chave (HKDF-SHA256) para gerar uma chave de sessão AES-256-GCM.

### 3.4 Cenários de Simulação
O sistema foi validado através de um cenário de simulação contendo três unidades navais (Fragata, Corveta e Submarino), operando em canais de comunicação independentes e trocando dados táticos de alvos detectados sob condições de instabilidade de rede. Além disso, foram realizadas simulações de escalabilidade aumentando o número de nós para avaliar o tempo de convergência da rede Mesh e o impacto do aumento no número de conexões seguras simultâneas.

## 4. DESENVOLVIMENTO / RESULTADOS
Os testes realizados demonstraram a viabilidade técnica da implementação de segurança pós-quântica em redes táticas navais.

### 4.1 Eficiência e Overhead
As métricas coletadas indicam que o protocolo híbrido NTSM apresenta um aumento no tamanho do *handshake* tático devido ao tamanho das chaves pós-quânticas. A Tabela 1 detalha a comparação entre as tecnologias avaliadas:

Tabela 1 – Comparação de Tamanhos e Desempenho Tático

| Algoritmo | Chave Pública (bytes) | Texto Cifrado (bytes) | Handshake (bytes) | Tempo Establ. (s)* | Overhead |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Clássico (X25519) | 32 | 32 | 64 | 0,21 | 1,0x |
| Pós-Quântico (ML-KEM-768) | 1184 | 1088 | 2272 | 7,57 | 35,5x |
| **NTSM Híbrido (V1)** | **1216** | **1120** | **2336** | **7,78** | **36,5x** |

Fonte: Elaborada pelo autor (2026).
* Estimado para link rádio HF operando a 2,4 kbps.

A análise comparativa revela que o protocolo apresentou um overhead de aproximadamente 36,5x em relação à criptografia clássica pura.

### 4.2 Viabilidade e Limitações em Meios Navais
Em uma análise puramente matemática baseada na banda base, um enlace de rádio HF operando a 2,4 kbps levaria aproximadamente 7,78 segundos para transmitir os 2.336 bytes do *handshake* híbrido. Contudo, é imperativo reconhecer que, em condições operacionais reais regidas por protocolos como o **STANAG 5066**, este tempo é significativamente subestimado.

A natureza *half-duplex* dos transceptores navais impõe tempos de reversão (*turnaround times*) e sincronização de preâmbulos que, somados à dispersão de blocos de codificação (*interleavers* longos conforme STANAG 4539), podem elevar o tempo de estabelecimento da sessão para a faixa de **25 a 40 segundos**. Além disso, o tamanho da carga útil PQC desafia os limites de Unidade Máxima de Transferência (MTU) tática, exigindo mecanismos robustos de fragmentação e correção de erros (FEC) para evitar a desintegração da negociação em ambientes de alto ruído ionosférico.

### 4.3 Validação do Protocolo V2 e Análise de Escalabilidade Realista
Para avaliar a resiliência em cenários de maior densidade operacional, foram conduzidos testes de escalabilidade no **NTSM Protocol V2**, que incorpora as restrições físicas do rádio HF e assinaturas digitais ML-DSA. Os resultados refletem uma camada de enlace realista em rádio multiponto simplex.

Os novos testes revelaram o impacto drástico do realismo tático:
*   **Cenário com 10 nós:** O tempo de convergência excedeu os 30 segundos, evidenciando o gargalo imposto pela fragmentação de pacotes PQC e o regime *half-duplex*.
*   **Cenário com 20 nós:** A rede não atingiu convergência estável em tempo tático útil, validando as críticas sobre a contenção de meio (CSMA/CA) e a necessidade de protocolos MAC determinísticos.

Estes resultados empíricos forçaram a evolução do NTSM para incluir *Tactical Identity Caching*, demonstrando que a segurança pós-quântica em ambiente naval é viável apenas através de uma gestão rigorosa de emissões e fragmentação.

## 5. CONCLUSÕES
O NTSM Protocol V2 validou a viabilidade lógica e os desafios operacionais da segurança pós-quântica na Amazônia Azul. A transição do laboratório para o convés, documentada nesta versão, comprovou que o overhead da PQC exige refinamentos profundos na gestão de rede. Trabalhos futuros focarão na otimização das assinaturas ML-DSA e na integração com o padrão Link-BR2 para interoperabilidade nacional.

## REFERÊNCIAS BIBLIOGRÁFICAS
BERNSTEIN, D. J. Introduction to post-quantum cryptography. **Post-quantum cryptography**, p. 1-14, 2009.

BRASIL. Marinha do Brasil. **Portaria EMA/MB nº 79, de 5 de maio de 2025**. Aprova as Diretrizes Estratégicas para o Sistema de Ciência, Tecnologia e Inovação da Marinha. Brasília: Estado-Maior da Armada, 2025. Disponível em: https://www.marinha.mil.br/dgdntm/sites/www.marinha.mil.br.dgdntm/files/arquivos/Port-79-2025-EMA-Aprova-Diretrizes-Estrategica-SCTMB.pdf. Acesso em: 21 mai. 2026.

BRASIL. Marinha do Brasil. **Plano Estratégico da Marinha 2040 (PEM 2040)**. Brasília: Marinha do Brasil, 2020.

KREUTZ, D. et al. Software-Defined Networking: A Comprehensive Survey. **Proceedings of the IEEE**, v. 103, n. 1, p. 14-76, 2015.

NIST. **FIPS 203: Module-Lattice-Based Key-Encapsulation Mechanism Standard**. Gaithersburg: National Institute of Standards and Technology, 2024.

SHOR, P. W. Algorithms for quantum computation: discrete logarithms and factoring. **Proceedings of the 35th Annual Symposium on Foundations of Computer Science**, p. 124-134, 1994.

SIMPÓSIO DE CRIPTOGRAFIA PÓS-QUÂNTICA DE DEFESA, 1., 2026, Rio de Janeiro. **[Anais...]**. Rio de Janeiro: Centro de Análises de Sistemas Navais (CASNAV), 2026. Disponível em: https://www.even3.com.br/e/i-simposio-de-criptografia-pos-quantica-de-defesa-720857. Acesso em: 27 mai. 2026.

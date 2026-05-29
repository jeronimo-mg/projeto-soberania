# Esqueleto do Artigo Científico: Naval Tactical Secure Mesh (NTSM)

**Título Sugerido:** Naval Tactical Secure Mesh (NTSM): Resiliência e Soberania Pós-Quântica nas Comunicações da Amazônia Azul

---

## 1. Elementos Pré-Textuais
- **Título (Português/Inglês)**
- **Autores e Filiação**
- **Resumo (Abstract):** Síntese do problema (vulnerabilidade quântica e negação de SATCOM), objetivo (NTSM), metodologia e resultados esperados.
- **Palavras-chave (Keywords):** Redes MANET; Criptografia Pós-Quântica; Soberania Tecnológica; Defesa Cibernética Naval.

## 2. Introdução (Peso 2 no Edital)
- **Contextualização:** A importância estratégica da Amazônia Azul e os desafios de Comando e Controle (C2).
- **Problematização:** A dependência de sistemas centralizados (SATCOM) e a ameaça iminente da computação quântica às criptografias atuais (AES/RSA/ECC).
- **Justificativa:** Alinhamento com o PEM 2040 e a necessidade de autonomia tecnológica nacional.
- **Objetivos:** Desenvolver e validar um protocolo Mesh descentralizado e resistente a ataques quânticos.

## 3. Fundamentação Teórica
- **Estado da Arte:** Links táticos atuais (LINK-BR2, STERNA) e redes Mobile Ad-hoc (MANET).
- **Criptografia Pós-Quântica (PQC):** Algoritmos baseados em redes (Lattice-based) selecionados pelo NIST (ML-KEM e ML-DSA).
- **Soberania Tecnológica:** A visão da DGDNTM para a independência de fornecedores externos.

## 4. Metodologia (Peso 5 no Edital)
- **Design do Protocolo NTSM:** Arquitetura da rede e lógica de roteamento dinâmico.
- **Implementação Criptográfica:** Detalhamento do esquema híbrido (Clássico + PQC).
- **Ambiente de Simulação:** Uso de ferramentas como Scapy, Docker e redes virtuais para testar a resiliência.
- **Métricas de Avaliação:** Latência, overhead de pacotes (devido às chaves PQC maiores) e taxa de entrega em cenários de interferência.

## 5. Desenvolvimento e Resultados (Peso 5 no Edital)
- **Análise da Eficiência:** Comparação do NTSM com protocolos convencionais.
- **Resistência a Ataques:** Simulação de interceptação e tentativa de quebra de chaves.
- **Viabilidade de Implantação:** Discussão sobre o uso em hardware de rádio definido por software (SDR) da Marinha.

## 6. Conclusão (Peso 3 no Edital)
- **Síntese das Contribuições:** Como o NTSM fortalece a defesa nacional.
- **Trabalhos Futuros:** Integração com sistemas submarinos (acústicos) e satélites de órbita baixa (LEO).

## 7. Referências Bibliográficas (Peso 1 no Edital)
- Normatização conforme ABNT NBR 6023.
- Inclusão de fontes primárias da Marinha (PEM 2040) e artigos científicos recentes sobre PQC (2024-2026).

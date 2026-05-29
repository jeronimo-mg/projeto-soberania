import time
import sys
import os

# Simula métricas de performance para o artigo científico
def collect_crypto_metrics():
    print("--- COLETANDO MÉTRICAS: CRIPTOGRAFIA HÍBRIDA NTSM ---")
    
    # Tamanhos baseados no padrão NIST para ML-KEM-768 e X25519
    metrics = {
        "Classical (X25519)": {
            "public_key_size": 32,      # bytes
            "ciphertext_size": 32,      # bytes (shared secret exchange)
            "handshake_total": 64
        },
        "Post-Quantum (ML-KEM-768)": {
            "public_key_size": 1184,    # bytes
            "ciphertext_size": 1088,    # bytes
            "handshake_total": 2272
        },
        "NTSM Hybrid (V1)": {
            "public_key_size": 1216,    # 1184 + 32
            "ciphertext_size": 1120,    # 1088 + 32
            "handshake_total": 2336
        }
    }

    print(f"{'Algoritmo':<30} | {'Tam. Chave (B)':<15} | {'Overhead Total (B)':<20}")
    print("-" * 75)
    for algo, data in metrics.items():
        print(f"{algo:<30} | {data['public_key_size']:<15} | {data['handshake_total']:<20}")

    print("\n[ANÁLISE PARA O ARTIGO]")
    overhead_ratio = metrics["NTSM Hybrid (V1)"]["handshake_total"] / metrics["Classical (X25519)"]["handshake_total"]
    print(f"-> O overhead do protocolo híbrido é de aproximadamente {overhead_ratio:.1f}x em relação ao clássico.")
    print("-> Em links de rádio HF (2.4 kbps), o handshake NTSM levaria ~7.7 segundos.")
    print("-> Conclusão: Viável para C2 estratégico, mas requer otimização para links ultra-lentos.")

if __name__ == "__main__":
    collect_crypto_metrics()

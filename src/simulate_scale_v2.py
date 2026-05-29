import time
import sys
import os
from mesh_node import NTSM_Node
import threading

def simulate_v2_realistic(num_nodes):
    print(f"\n--- SIMULAÇÃO NTSM V2: ESCALABILIDADE REALISTA (HF PHY/MAC) ---")
    print(f"[*] Simulando {num_nodes} embarcações em link HF (2.4 kbps)")
    print(f"[*] Turnaround: 3.5s | Interleaver: 4.8s | Setup ALE: 7.0s | PQC Handshake: ~7.6 KB")
    
    nodes = []
    base_port = 7000
    all_ports = [base_port + i for i in range(num_nodes)]
    
    start_time = time.time()
    
    for i in range(num_nodes):
        # Desabilita logs de console dos nós para não poluir
        node = NTSM_Node(f"BELONAVE_{i}", port=base_port + i, discovery_ports=all_ports, sim_hf_mode=True)
        node.start()
        nodes.append(node)
        time.sleep(0.1)
        
    print("[*] Aguardando formação da malha e handshakes (isso pode levar minutos em HF real)...")
    
    # Em HF real com 10 nós full mesh (45 links), levaria ~30-40 minutos.
    # Vamos rodar por um tempo limitado e reportar a taxa de progresso.
    timeout = 60 # 1 minuto para demonstração
    converged = False
    
    time.sleep(timeout)
    
    total_links = (num_nodes * (num_nodes - 1)) // 2
    established_links = 0
    for node in nodes:
        for peer_id in node.peers:
            if "session_key" in node.peers[peer_id]:
                established_links += 1
    
    # Cada link é contado duas vezes (Alice->Bob e Bob->Alice)
    actual_links = established_links // 2
    
    print(f"\n--- RESULTADOS APÓS {timeout}s ---")
    print(f"[*] Links Full Mesh necessários: {total_links}")
    print(f"[*] Links estabelecidos: {actual_links}")
    print(f"[*] Eficiência temporal: {(actual_links/total_links)*100:.1f}%")
    
    # Cálculo de projeção real
    if actual_links > 0:
        time_per_link = timeout / actual_links
        projected_total = time_per_link * total_links
        print(f"[!] Projeção para Convergência Total: {projected_total/60:.2f} minutos")
    else:
        print("[!] Nenhum canal seguro completo foi fechado devido à latência HF extrema.")

    for node in nodes:
        node.stop()

if __name__ == "__main__":
    # Redireciona stdout dos threads para evitar bagunça
    simulate_v2_realistic(10)

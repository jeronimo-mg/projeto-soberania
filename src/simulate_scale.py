import time
import sys
from mesh_node import NTSM_Node
import threading

def simulate_scale(num_nodes):
    print(f"\n--- INICIANDO SIMULAÇÃO DE ESCALABILIDADE: {num_nodes} NÓS ---")
    nodes = []
    base_port = 6000
    all_ports = [base_port + i for i in range(num_nodes)]
    
    start_time = time.time()
    
    for i in range(num_nodes):
        node = NTSM_Node(f"NODE_{i}", port=base_port + i, discovery_ports=all_ports)
        # Suppress prints to avoid terminal flood
        node.start()
        nodes.append(node)
        time.sleep(0.05) 
        
    print("Aguardando convergência da rede Mesh...")
    
    target_edges = num_nodes - 1
    converged = False
    
    while not converged and (time.time() - start_time) < 30:
        converged = True
        for node in nodes:
            if len(node.peers) < target_edges:
                converged = False
                break
        time.sleep(0.5)
        
    end_time = time.time()
    
    if converged:
        convergence_time = end_time - start_time
        print(f"[*] SUCESSO: A rede convergiu em {convergence_time:.2f} segundos.")
        print(f"[*] Total de canais seguros Pós-Quânticos estabelecidos: {(num_nodes * (num_nodes - 1)) // 2}")
    else:
        print("[!] Timeout. A rede não convergiu completamente.")
        convergence_time = -1
        
    for node in nodes:
        node.stop()
        
    return convergence_time

if __name__ == "__main__":
    import os
    # Temporarily suppress stdout from nodes
    sys.stdout = open(os.devnull, 'w')
    
    nodes_10 = simulate_scale(10)
    
    # Restore stdout
    sys.stdout = sys.__stdout__
    print(f"Resultado para 10 nós: Convergência em {nodes_10:.2f}s")
    
    sys.stdout = open(os.devnull, 'w')
    time.sleep(2)
    nodes_20 = simulate_scale(20)
    
    sys.stdout = sys.__stdout__
    print(f"Resultado para 20 nós: Convergência em {nodes_20:.2f}s")

import time
import random
import os
import threading
from mesh_node import NTSM_Node

class BattleScenario:
    def __init__(self):
        self.nodes = []
        self.scenario_running = True

    def create_force_task(self):
        """Cria uma Força-Tarefa simulada com diferentes unidades."""
        units = [
            ("FRAGATA_DEFENSORA", 5001),
            ("CORVETA_CABOCLO", 5002),
            ("SUBMARINO_REACHUELO", 5003)
        ]
        
        all_ports = [u[1] for u in units]
        
        for name, port in units:
            node = NTSM_Node(name, port=port, discovery_ports=all_ports)
            node.start()
            self.nodes.append(node)
            time.sleep(0.5) 

    def simulate_tactical_exchange(self):
        """Simula a troca de dados de alvos detectados entre as unidades."""
        targets = [
            "CONTATO_AEREO_DESCONHECIDO | RUMO: 045 | VEL: 450kts",
            "CONTATO_SUPERFICIE_SUSPEITO | POS: 22.1S 44.2W",
            "ANOMALIA_MAGNETICA_SUBMARINA | PROF: 200m"
        ]

        print("\n--- INICIANDO SIMULAÇÃO DE CENÁRIO TÁTICO ---\n")
        
        count = 0
        while count < 5:
            # Seleciona um emissor e um receptor aleatórios
            sender = random.choice(self.nodes)
            
            # O emissor tenta encontrar vizinhos descobertos
            if sender.peers:
                target_peer_id = random.choice(list(sender.peers.keys()))
                intel = random.choice(targets)
                
                print(f"[CENÁRIO] {sender.node_id} detectou inteligência. Enviando para {target_peer_id}...")
                sender.send_tactical_data(target_peer_id, intel)
            else:
                print(f"[CENÁRIO] {sender.node_id} aguardando descoberta de rede...")
            
            time.sleep(3)
            count += 1

    def run(self):
        try:
            self.create_force_task()
            time.sleep(10) # Tempo para descoberta mútua (beacons)
            self.simulate_tactical_exchange()
        finally:
            print("\n--- ENCERRANDO SIMULAÇÃO ---")
            for node in self.nodes:
                node.stop()

if __name__ == "__main__":
    # Ajuste para permitir múltiplos binds em endereços locais para teste
    # Nota: No Windows, o broadcast pode precisar de ajustes dependendo da interface.
    scenario = BattleScenario()
    scenario.run()

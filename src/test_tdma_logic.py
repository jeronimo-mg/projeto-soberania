import time
import threading

class TDMALogicTester:
    def __init__(self, num_nodes, slot_duration):
        self.num_nodes = num_nodes
        self.slot_duration = slot_duration
        self.channel_busy_by = None
        self.collisions = 0

    def node_process(self, node_id, node_index, start_time):
        # Simula 2 ciclos
        for _ in range(2):
            while True:
                elapsed = time.time() - start_time
                current_slot = int(elapsed / self.slot_duration) % self.num_nodes
                
                # Só tenta transmitir se estiver no meio do slot (evita bordas)
                fraction = (elapsed % self.slot_duration) / self.slot_duration
                
                if current_slot == node_index and 0.1 < fraction < 0.7:
                    if self.channel_busy_by is not None and self.channel_busy_by != node_id:
                        self.collisions += 1
                    
                    self.channel_busy_by = node_id
                    time.sleep(self.slot_duration * 0.5) # Transmite por metade do slot
                    self.channel_busy_by = None
                    # Espera o slot acabar para não re-entrar no mesmo ciclo
                    time.sleep(self.slot_duration * 0.4)
                    break
                
                time.sleep(0.01)

def run_test():
    num_nodes = 4
    slot_time = 2.0
    tester = TDMALogicTester(num_nodes, slot_time)
    
    print("--- TESTE DE VALIDACAO DO LACO TDMA (V3) ---")
    print(f"Configuracao: {num_nodes} navios | Slot: {slot_time}s")
    
    start_time = time.time()
    threads = []
    
    for i in range(num_nodes):
        t = threading.Thread(target=tester.node_process, args=(f"NAVIO_{i}", i, start_time))
        threads.append(t)
        t.start()

    end_test_time = start_time + (num_nodes * slot_time * 2)
    while time.time() < end_test_time:
        elapsed = time.time() - start_time
        who = tester.channel_busy_by if tester.channel_busy_by else "LIVRE"
        
        bar = ["-"] * num_nodes
        if tester.channel_busy_by:
            idx = int(tester.channel_busy_by.split('_')[1])
            bar[idx] = "X"
        
        print(f"T+{elapsed:04.1f}s | {' '.join(bar)} | Ativo: {who}")
        time.sleep(0.4)

    for t in threads:
        t.join()
        
    print(f"\nTotal de Colisoes: {tester.collisions}")
    if tester.collisions == 0:
        print("RESULTADO: SUCESSO - TDMA VALIDADO")
    else:
        print("RESULTADO: FALHA - COLISOES DETECTADAS")

if __name__ == "__main__":
    run_test()

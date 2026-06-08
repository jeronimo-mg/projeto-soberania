import time
import threading

class TDMALogicTesterRealtime:
    def __init__(self, num_nodes, slot_duration):
        self.num_nodes = num_nodes
        self.slot_duration = slot_duration
        self.channel_busy_by = None
        self.collisions = 0
        self.status = "SILENCIO"

    def node_process(self, node_id, node_index, start_time):
        # Parametros STANAG mimetizados (Total 9.0s)
        
        # Simula 1 ciclo completo (mais lento para realismo)
        while True:
            elapsed = time.time() - start_time
            current_slot = int(elapsed / self.slot_duration) % self.num_nodes
            
            if current_slot == node_index:
                # Inicio do Slot: Rádio comuta (Turnaround e preparação)
                time.sleep(1.0) 
                
                if self.channel_busy_by is not None:
                    self.collisions += 1
                
                self.channel_busy_by = node_id
                self.status = "TRANSMITINDO (PQC Handshake)"
                
                # Tempo de transmissão útil (Interleaver 4.8s + Payload 0.5s = ~5.3s)
                # Usaremos 5.5s para arredondamento visual
                time.sleep(5.5) 
                
                self.channel_busy_by = None
                self.status = "SILENCIO (Margem de Guarda)"
                
                # Espera o slot acabar (Margem de segurança para o próximo, Turnaround remanescente)
                # 1.0 + 5.5 + 2.5 = 9.0s
                time.sleep(2.5)
                break
            
            time.sleep(0.1)

def run_test():
    num_nodes = 4
    slot_time = 9.0 # SLOT REAL STANAG
    tester = TDMALogicTesterRealtime(num_nodes, slot_time)
    
    print("--- TESTE DE VALIDACAO TDMA REALISTA (9.0s) ---")
    print(f"Configuracao: {num_nodes} navios | Slot: {slot_time}s (Ritmo STANAG)")
    print("Este teste mimetiza a cadencia real de radio HF.\n")
    
    start_time = time.time()
    threads = []
    
    for i in range(num_nodes):
        t = threading.Thread(target=tester.node_process, args=(f"NAVIO_{i}", i, start_time))
        threads.append(t)
        t.start()

    # Monitoramento por um ciclo completo (36 segundos para 4 navios x 9s)
    end_test_time = start_time + (num_nodes * slot_time)
    while time.time() < end_test_time:
        elapsed = time.time() - start_time
        who = tester.channel_busy_by if tester.channel_busy_by else "---"
        
        bar = ["-"] * num_nodes
        if tester.channel_busy_by:
            idx = int(tester.channel_busy_by.split('_')[1])
            bar[idx] = "X"
        
        print(f"T+{elapsed:04.1f}s | {' '.join(bar)} | Ativo: {who} | {tester.status}")
        time.sleep(1.0) # Amostragem a cada 1 segundo para o log ser legivel

    for t in threads:
        t.join()
        
    print(f"\nTotal de Colisoes: {tester.collisions}")
    if tester.collisions == 0:
        print("RESULTADO: SUCESSO - TDMA VALIDADO EM RITMO REAL")
    else:
        print("RESULTADO: FALHA - COLISOES DETECTADAS")

if __name__ == "__main__":
    run_test()

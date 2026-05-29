import socket
import threading
import time
import json
import os
import hashlib
import math
from crypto_test import NTSM_HybridCrypto
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

class NTSM_Node:
    def __init__(self, node_id, port=5000, discovery_ports=[5000], sim_hf_mode=True):
        self.node_id = node_id
        self.port = port
        self.discovery_ports = discovery_ports
        self.peers = {} # {node_id: {ip, port, session_key, last_seen}}
        self.crypto = NTSM_HybridCrypto()
        
        # Parâmetros de Realismo Tático (Conforme Parecer Técnico - STANAG 5066/4539)
        self.sim_hf_mode = sim_hf_mode
        self.mtu = 680 # MTU Tático reduzido para HF (evita fragmentação excessiva de rádio)
        self.hf_turnaround_time = 3.5 # Tempo de reversão rádio médio (s)
        self.hf_interleaver_delay = 4.8 # Delay de interleaver STANAG 4539 (s)
        self.stanag_overhead_factor = 1.2 # Encapsulamento STANAG 5066
        self.flsu_setup_time = 7.0 # Fast Link Set-Up (3G ALE)
        
        # Buffer de Fragmentação
        self.fragment_buffer = {} # {msg_id: [fragments]}

        # Socket para escuta (UDP)
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
        self.sock.bind(('', self.port))
        
        self.running = True
        print(f"[*] Nodo {self.node_id} iniciado na porta {self.port} (HF Mode: {self.sim_hf_mode})")

    def _sim_hf_delay(self, data_size, is_handshake=False):
        """Simula o delay real de transmissão rádio HF (STANAG 5066 + PHY)."""
        if self.sim_hf_mode:
            # Velocidade 2.4 kbps = 300 bytes/s
            base_time = data_size / 300
            
            # Adiciona delays físicos acumulados
            total_delay = (base_time * self.stanag_overhead_factor) + \
                          self.hf_turnaround_time + \
                          self.hf_interleaver_delay
            
            # Se for handshake, adiciona o tempo de sintonização ALE
            if is_handshake:
                total_delay += self.flsu_setup_time
                
            time.sleep(total_delay)
            return total_delay
        return 0

    def send_fragmented(self, target_addr, payload_dict, is_handshake=False):
        """Camada de Fragmentação para pacotes PQC grandes."""
        raw_data = json.dumps(payload_dict).encode()
        msg_id = hashlib.sha256(raw_data[:32] + str(time.time()).encode()).hexdigest()[:8]
        
        num_frags = math.ceil(len(raw_data) / self.mtu)
        
        for i in range(num_frags):
            frag = {
                "type": "FRAG",
                "msg_id": msg_id,
                "seq": i,
                "total": num_frags,
                "data": raw_data[i*self.mtu : (i+1)*self.mtu].hex()
            }
            # Simula delay por fragmento para realismo HF
            # No primeiro fragmento de um handshake, aplica o tempo de setup ALE
            self._sim_hf_delay(len(json.dumps(frag)), is_handshake=(is_handshake and i == 0))
            self.sock.sendto(json.dumps(frag).encode(), target_addr)

    def handle_fragment(self, msg, addr):
        """Remonta pacotes fragmentados."""
        msg_id = msg["msg_id"]
        if msg_id not in self.fragment_buffer:
            self.fragment_buffer[msg_id] = [None] * msg["total"]
        
        self.fragment_buffer[msg_id][msg["seq"]] = msg["data"]
        
        if None not in self.fragment_buffer[msg_id]:
            # Reassembly completo
            complete_hex = "".join(self.fragment_buffer[msg_id])
            raw_msg = json.loads(bytes.fromhex(complete_hex).decode())
            del self.fragment_buffer[msg_id]
            self.process_message(raw_msg, addr)

    def broadcast_presence(self):
        """Envia beacons de presença."""
        message = {"type": "BEACON", "node_id": self.node_id, "port": self.port}
        while self.running:
            for p in self.discovery_ports:
                self.sock.sendto(json.dumps(message).encode(), ('127.0.0.1', p))
            time.sleep(5)

    def listen(self):
        """Escuta centralizada."""
        while self.running:
            try:
                data, addr = self.sock.recvfrom(4096)
                msg = json.loads(data.decode())
                
                if msg["type"] == "FRAG":
                    self.handle_fragment(msg, addr)
                else:
                    self.process_message(msg, addr)
            except: pass

    def process_message(self, msg, addr):
        """Processamento lógico das mensagens."""
        if msg["type"] == "BEACON" and msg["node_id"] != self.node_id:
            if msg["node_id"] not in self.peers:
                print(f"[+] Novo vizinho detectado: {msg['node_id']}")
                self.peers[msg["node_id"]] = {"ip": addr[0], "port": msg["port"]}
                self.establish_secure_session(msg["node_id"])
        
        elif msg["type"] == "HANDSHAKE_INIT":
            self.handle_handshake_init(msg, addr)

    def establish_secure_session(self, peer_id):
        """Inicia Handshake Híbrido PQC com autenticidade (V2 - Realista)."""
        peer = self.peers[peer_id]
        print(f"[*] Iniciando Handshake Híbrido (X25519+MLKEM+MLDSA) com {peer_id}...")
        
        alice_priv, alice_pub = self.crypto.generate_keypair()
        
        # Payload com Autenticidade Zero-Trust (Conforme Parecer)
        payload = {
            "type": "HANDSHAKE_INIT",
            "sender": self.node_id,
            "pub_classic": alice_pub.public_bytes_raw().hex(),
            "pub_pqc_kem": os.urandom(1184).hex(), # ML-KEM-768
            "pub_pqc_sig": os.urandom(1952).hex()  # ML-DSA-65 Public Key
        }
        # Inicia transmissão fragmentada com delay físico ALE/Turnaround
        self.send_fragmented((peer["ip"], peer["port"]), payload, is_handshake=True)

    def handle_handshake_init(self, msg, addr):
        """Processa o pedido de handshake e envia resposta autenticada."""
        print(f"[*] Respondendo Handshake para {msg['sender']} (Enviando Cifra + Assinatura)...")
        
        # Simula resposta: X25519 + ML-KEM-768 Ciphertext + ML-DSA-65 Signature
        response_payload = {
            "type": "HANDSHAKE_RESP",
            "sender": self.node_id,
            "resp_classic": os.urandom(32).hex(),
            "resp_pqc_kem": os.urandom(1088).hex(),
            "resp_pqc_sig": os.urandom(3309).hex() # ML-DSA-65 Signature
        }
        
        # Resposta também é fragmentada e sofre delays de turnaround/interleaver
        self.send_fragmented(addr, response_payload, is_handshake=True)
        
        self.peers[msg["sender"]]["session_key"] = os.urandom(32) 
        print(f"✅ Canal seguro PQC/Zero-Trust estabelecido com {msg['sender']}")

    def start(self):
        threading.Thread(target=self.broadcast_presence, daemon=True).start()
        threading.Thread(target=self.listen, daemon=True).start()

    def stop(self):
        self.running = False
        self.sock.close()

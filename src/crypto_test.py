import hashlib
import os
import json
from cryptography.hazmat.primitives.asymmetric import x25519
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

class TPM2_Mock:
    """Simula um enclave de hardware seguro (TPM 2.0)."""
    def __init__(self, node_id):
        self.node_id = node_id
        self._master_secret = os.urandom(32) # Nunca sai do TPM
        # Chaves de identidade de longo prazo (ML-DSA)
        self._sig_priv = os.urandom(4032)
        self.sig_pub = os.urandom(1952)
        
    def sign_handshake(self, data):
        """Assina dados dentro do enclave, a chave privada não é exposta."""
        # ML-DSA-65 Signature: 3309 bytes
        # Simula assinatura usando um hash do master secret para ser "determinístico" na simulação
        sig_base = hashlib.sha256(self._sig_priv + data).digest()
        # Preenche até 3309 bytes
        return (sig_base * 104)[:3309]

class TacticalIdentityCache:
    """Gerencia o cache de chaves pré-compartilhadas (Port Sync)."""
    def __init__(self):
        self.cache = {} # {node_id: {"pub_sig": bytes, "pub_kem": bytes}}
        
    def load_fleet_registry(self, fleet_data):
        """Carrega identidades de outras embarcações (simulando sync no porto)."""
        self.cache.update(fleet_data)
        
    def get_identity(self, node_id):
        return self.cache.get(node_id)

class NTSM_HybridCrypto:
    def __init__(self, node_id="LOCAL"):
        self.algo_name = "NTSM-Hybrid-V3 (TDMA + TPM Caching)"
        self.tpm = TPM2_Mock(node_id)
        self.cache = TacticalIdentityCache()
        
    def generate_ephemeral_keypair(self):
        """Gera chaves efêmeras clássicas (X25519)."""
        private_key = x25519.X25519PrivateKey.generate()
        public_key = private_key.public_key()
        return private_key, public_key

    def verify(self, public_key, data, signature):
        """Verifica assinatura ML-DSA-65 (Simulado)."""
        # Simplificação: verifica se o tamanho está correto
        return len(signature) == 3309

    def derive_hybrid_key(self, classical_shared, pqc_shared):
        combined_secret = classical_shared + pqc_shared
        hkdf = HKDF(
            algorithm=hashes.SHA256(),
            length=32,
            salt=None,
            info=b"NTSM Tactical Session Key",
        )
        return hkdf.derive(combined_secret)

def run_simulation():
    print(f"--- Simulando Protocolo NTSM V3 (TPM Caching & Zero Trust) ---")
    
    # Simulação do "Port Sync" (Sincronização no porto antes da missão)
    print("[*] Sincronizando Caches de Identidade no Porto...")
    fleet_registry = {
        "ALICE_01": {"pub_sig": os.urandom(1952), "pub_kem": os.urandom(1184)},
        "BOB_02": {"pub_sig": os.urandom(1952), "pub_kem": os.urandom(1184)}
    }
    
    crypto_alice = NTSM_HybridCrypto("ALICE_01")
    crypto_alice.tpm.sig_pub = fleet_registry["ALICE_01"]["pub_sig"] # injeta pubkey conhecida
    crypto_alice.cache.load_fleet_registry(fleet_registry)
    
    crypto_bob = NTSM_HybridCrypto("BOB_02")
    crypto_bob.tpm.sig_pub = fleet_registry["BOB_02"]["pub_sig"]
    crypto_bob.cache.load_fleet_registry(fleet_registry)

    # 1. Alice quer falar com Bob.
    print("\n[Alice] Iniciando Handshake Otimizado (Cache Hit).")
    alice_priv, alice_pub = crypto_alice.generate_ephemeral_keypair()
    
    # Alice NÃO envia pub_sig (1952 bytes) nem pub_kem longa. 
    # Ela usa apenas o ID e a efêmera clássica.
    payload_to_bob = {
        "sender": "ALICE_01",
        "pub_classic": alice_pub.public_bytes_raw().hex(),
        # Redução dramática: Sem ML-DSA e ML-KEM pub keys no ar!
    }
    print(f"  -> Carga transmitida: {len(json.dumps(payload_to_bob))} bytes (vs 3100+ bytes originais)")

    # 2. Bob recebe e verifica no cache
    print("\n[Bob] Handshake recebido. Consultando TPM Cache...")
    cached_alice = crypto_bob.cache.get_identity(payload_to_bob["sender"])
    if not cached_alice:
        print("[!] Identidade desconhecida. Abortando.")
        return
        
    bob_priv, bob_pub = crypto_bob.generate_ephemeral_keypair()
    classical_shared_bob = bob_priv.exchange(alice_pub)
    
    pqc_shared_bob = os.urandom(32) 
    pqc_ciphertext = os.urandom(1088) # Bob usa a pub_kem do cache da Alice para encapsular
    
    # Bob assina com seu TPM
    handshake_data = bob_pub.public_bytes_raw() + pqc_ciphertext
    bob_signature = crypto_bob.tpm.sign_handshake(handshake_data)

    response_to_alice = {
        "sender": "BOB_02",
        "resp_classic": bob_pub.public_bytes_raw().hex(),
        "resp_pqc_kem": pqc_ciphertext.hex(),
        "signature": bob_signature.hex() # A assinatura ainda vai, a menos que otimizada
    }
    
    session_key_bob = crypto_bob.derive_hybrid_key(classical_shared_bob, pqc_shared_bob)

    # 3. Alice recebe, verifica e finaliza
    print("\n[Alice] Resposta recebida. Verificando assinatura via Cache...")
    cached_bob = crypto_alice.cache.get_identity(response_to_alice["sender"])
    
    if crypto_alice.verify(cached_bob["pub_sig"], handshake_data, bytes.fromhex(response_to_alice["signature"])):
        print("  -> Assinatura ML-DSA validada com sucesso.")
        
    classical_shared_alice = alice_priv.exchange(bob_pub)
    session_key_alice = crypto_alice.derive_hybrid_key(classical_shared_alice, pqc_shared_bob)
    
    assert session_key_alice == session_key_bob
    print(f"\n✅ SUCESSO: Canal seguro estabelecido com EMCON reduzido!")

if __name__ == "__main__":
    run_simulation()
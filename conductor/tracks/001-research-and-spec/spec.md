# Naval Tactical Secure Mesh (NTSM): Protocol Specification v0.1

## 1. Introduction
The NTSM is a decentralized, quantum-resistant communication protocol designed for naval operations in environments with restricted or denied satellite access.

## 2. Network Architecture
### 2.1 Topology
- **Mobile Ad-hoc Network (MANET)**: Decentralized, peer-to-peer.
- **Node Types**: 
  - *Full Node*: Surface ships with high power and compute.
  - *Edge Node*: UAVs, USVs, and AUVs (resource-constrained).
- **Discovery**: Dynamic neighbor discovery via broadcast beacons.

### 2.2 Routing
- **Protocol**: Modified OLSR (Optimized Link State Routing) or BATMAN-adv for high-mobility maritime environments.
- **Metric**: Signal-to-Noise Ratio (SNR) and Node Reliability.

## 3. Security Architecture (Hybrid Approach)
To ensure crypto-agility and backward compatibility.

### 3.1 Key Encapsulation (KEM)
- **Classical**: Elliptic Curve Diffie-Hellman (ECDH - Curve25519).
- **Post-Quantum**: ML-KEM-768 (formerly Kyber-768).
- **Hybrid Secret**: `SharedSecret = KDF(ClassicalSecret || QuantumSecret)`.

### 3.2 Digital Signatures
- **Classical**: Ed25519.
- **Post-Quantum**: ML-DSA-65 (formerly Dilithium3).

### 3.3 Data Encryption
- **Algorithm**: AES-256-GCM for authenticated encryption.
- **Re-keying**: Periodic rotating keys to maintain Forward Secrecy.

## 4. Messaging & Data Model
- **Serialization**: Google Protocol Buffers (Protobuf) for minimal overhead.
- **Priority Levels**:
  - `CRITICAL`: Tactical tracks, distress signals.
  - `ROUTINE`: Status updates, logistics.
  - `LOW`: General informational data.

## 5. Disruption-Tolerant Features (DTN)
- **Store-and-Forward**: Nodes store packets when no route is available and forward upon next contact.
- **Fragmentation**: Adaptive packet sizing based on link quality.

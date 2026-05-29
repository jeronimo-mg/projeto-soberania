import os
import time
import random
from rich.console import Console
from rich.table import Table
from rich.live import Live
from rich.panel import Panel
from rich.layout import Layout
from rich.text import Text

# Configuração do console
console = Console()

class TacticalDashboardV3:
    def __init__(self, node_id):
        self.node_id = node_id
        self.peers = [] # Lista de vizinhos [(ID, Status, Cripto)]
        self.messages = [] # Ultimas mensagens [(De, Cifrado, Decifrado)]
        self.session_status = "FORMAÇÃO DE MALHA..."
        
    def generate_layout(self) -> Layout:
        layout = Layout()
        layout.split_column(
            Layout(name="header", size=3),
            Layout(name="main"),
            Layout(name="footer", size=3),
        )
        layout["main"].split_row(
            Layout(name="peers_list", ratio=1),
            Layout(name="comms_log", ratio=2),
        )
        return layout

    def get_header(self):
        title = Text(f"⚓ SISTEMA NTSM V3 - DASHBOARD TÁTICO | NODO LOCAL: {self.node_id}", style="bold white on blue", justify="center")
        return Panel(title)

    def get_peers_table(self):
        table = Table(title="📡 Rede Mesh Naval (Topologia Full Mesh)")
        table.add_column("Unidade", style="cyan")
        table.add_column("Status", style="green")
        table.add_column("Segurança", style="yellow")
        
        for peer in self.peers:
            table.add_row(peer[0], "CONECTADO", "ML-KEM/ML-DSA")
        return Panel(table)

    def get_comms_log(self):
        table = Table(title="💬 Registro de Dados Táticos Pós-Quânticos", expand=True)
        table.add_column("Origem", style="magenta", width=15)
        table.add_column("Cifra AES-256 (GCM)", style="dim red", ratio=1)
        table.add_column("Inteligência Decifrada", style="bold green", ratio=1)
        
        for msg in self.messages[-10:]: # Mostra mais mensagens para o print ficar cheio
            table.add_row(msg[0], msg[1], msg[2])
        return Panel(table)

    def get_footer(self):
        status = Text(f"MODO: HF REALISTA | PROTOCOLO: TDMA ATIVO | STATUS: {self.session_status}", style="bold white")
        return Panel(status, style="blue")

def run_dashboard_simulation():
    dash = TacticalDashboardV3("FRAGATA_NITEROI")
    
    # Simulação da Força-Tarefa com 10 unidades
    fleet = [
        "FRAGATA_DEFENSORA", "CORVETA_CABOCLO", "SUBMARINO_REACHUELO", 
        "NDM_BAHIA", "FRAGATA_LIBERAL", "CORVETA_BARROSO", 
        "SUBMARINO_HUMAITA", "NAVIAL_IGUATEMI", "FRAGATA_INDMP"
    ]
    
    possible_intel = [
        "CONTATO_AEREO_DESCONHECIDO | RUMO: 045 | VEL: 400kts",
        "CONTATO_SUPERFICIE_SUSPEITO | POS: 22.1S 44.2W",
        "ANOMALIA_MAGNETICA | PROF: 150m",
        "SITUAÇÃO_NORMAL | PATRULHA_AZUL_S1",
        "OBJETIVO_ALCANÇADO | CANAL_SEGURO_ESTÁVEL",
        "ALERTA_EMCON | REDUÇÃO_DE_EMISSÕES_ATIVA"
    ]

    layout = dash.generate_layout()
    
    with Live(layout, refresh_per_second=4, screen=True):
        # 1. Simula descoberta rápida via TDMA/Cache (como no V3)
        for ship in fleet:
            dash.peers.append((ship,))
            time.sleep(0.2)
        
        dash.session_status = "OPERACIONAL (CONVERGIDO)"
        
        # 2. Loop de troca de mensagens táticas
        while True:
            sender = random.choice(fleet)
            intel = random.choice(possible_intel)
            encrypted = "0x" + os.urandom(12).hex().upper() + "..."
            dash.messages.append((sender, encrypted, intel))
            
            # Atualiza o layout
            layout["header"].update(dash.get_header())
            layout["peers_list"].update(dash.get_peers_table())
            layout["comms_log"].update(dash.get_comms_log())
            layout["footer"].update(dash.get_footer())
            
            time.sleep(1.0)

if __name__ == "__main__":
    try:
        run_dashboard_simulation()
    except KeyboardInterrupt:
        pass
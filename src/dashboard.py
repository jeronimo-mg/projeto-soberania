import os
import time
import random
from rich.console import Console
from rich.table import Table
from rich.live import Live
from rich.panel import Panel
from rich.layout import Layout
from rich.text import Text
from rich.progress import BarColumn, Progress, SpinnerColumn, TextColumn

# Configuração do console
console = Console()

class TacticalDashboard:
    def __init__(self, node_id):
        self.node_id = node_id
        self.peers = [] # Lista de vizinhos [(ID, Status, Latência)]
        self.messages = [] # Ultimas 5 mensagens [(De, Conteúdo, Cifrado)]
        self.session_status = "ESTABELECENDO..."
        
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
        title = Text(f"⚓ SISTEMA NTSM - DASHBOARD TÁTICO | NODO: {self.node_id}", style="bold white on blue", justify="center")
        return Panel(title)

    def get_peers_table(self):
        table = Table(title="📡 Vizinhos na Rede Mesh")
        table.add_column("Unidade Naval", style="cyan")
        table.add_column("Status", style="green")
        table.add_column("Criptografia", style="yellow")
        
        for peer in self.peers:
            table.add_row(peer[0], "CONECTADO", "HÍBRIDA (PQC)")
        return Panel(table)

    def get_comms_log(self):
        table = Table(title="💬 Registro de Comunicações Seguras", expand=True)
        table.add_column("Origem", style="magenta", width=15)
        table.add_column("Dados Cifrados (AES-GCM)", style="dim red", ratio=1)
        table.add_column("Dados Decifrados", style="bold green", ratio=1)
        
        for msg in self.messages[-6:]:
            table.add_row(msg[0], msg[1], msg[2])
        return Panel(table)

    def get_footer(self):
        status = Text(f"STATUS OPERACIONAL: {self.session_status} | REDE: MANET ATIVA", style="bold white")
        return Panel(status, style="blue")

def run_dashboard_simulation():
    node_name = os.getenv("NODE_NAME", "FRAGATA_NITEROI")
    dash = TacticalDashboard(node_name)
    
    # Simulação de dados para o dashboard
    possible_peers = ["CORVETA_BARROSO", "SUBMARINO_REACHUELO", "NAVIAL_OCEANICO"]
    possible_intel = [
        "CONTATO_AEREO_DESCONHECIDO | RUMO: 045",
        "CONTATO_SUPERFICIE_SUSPEITO",
        "ALVO_IDENTIFICADO | POS: 23.5S 46.6W",
        "SITUAÇÃO_NORMAL | PATRULHA_AZUL"
    ]

    layout = dash.generate_layout()
    
    with Live(layout, refresh_per_second=2, screen=True):
        dash.session_status = "OPERACIONAL"
        while True:
            # Simula descoberta de novos peers
            if len(dash.peers) < 3 and random.random() > 0.7:
                new_peer = possible_peers[len(dash.peers)]
                dash.peers.append((new_peer,))
            
            # Simula recebimento de mensagens
            if dash.peers and random.random() > 0.6:
                sender = random.choice(dash.peers)[0]
                intel = random.choice(possible_intel)
                encrypted = os.urandom(16).hex() + "..."
                dash.messages.append((sender, encrypted, intel))
            
            # Atualiza o layout
            layout["header"].update(dash.get_header())
            layout["peers_list"].update(dash.get_peers_table())
            layout["comms_log"].update(dash.get_comms_log())
            layout["footer"].update(dash.get_footer())
            
            time.sleep(1.5)

if __name__ == "__main__":
    try:
        run_dashboard_simulation()
    except KeyboardInterrupt:
        pass

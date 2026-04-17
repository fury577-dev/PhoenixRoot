import sys
import argparse
from scapy.all import *
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

console = Console()

def banner():
    banner_text = Text("Welcome Mr. fury577", style="bold cyan")
    console.print(Panel(banner_text, title="[bold red]PhoenixRoot - Poison[/bold red]", subtitle="LLMNR/NBT-NS Sniffer", border_style="red"))

def packet_callback(packet):
    if packet.haslayer(UDP):
        # LLMNR: UDP 5355
        if packet[UDP].dport == 5355:
            if packet.haslayer(DNS):
                query = packet[DNS].qd.qname.decode() if packet[DNS].qd else "Unknown"
                console.print(f"[bold yellow][!] LLMNR Query detected from {packet[IP].src}: [cyan]{query}[/cyan][/bold yellow]")
        
        # NBT-NS: UDP 137
        elif packet[UDP].dport == 137:
            if packet.haslayer(NBNSQueryRequest):
                query = packet[NBNSQueryRequest].QUESTION_NAME.decode() if packet[NBNSQueryRequest].QUESTION_NAME else "Unknown"
                console.print(f"[bold green][+] NBT-NS Query detected from {packet[IP].src}: [cyan]{query}[/cyan][/bold green]")

def start_sniffer(iface):
    console.print(f"[bold yellow][!] Sniffing LLMNR/NBT-NS queries on {iface}...[/bold yellow]")
    try:
        sniff(iface=iface, filter="udp and (port 5355 or port 137)", prn=packet_callback, store=0)
    except Exception as e:
        console.print(f"[bold red][!] Error: {e}[/bold red]")

def main():
    banner()
    parser = argparse.ArgumentParser(description="LLMNR/NBT-NS Sniffer (Responder-lite)")
    parser.add_argument("-i", "--interface", required=True, help="Network interface to sniff on")
    
    args = parser.parse_args()
    
    try:
        start_sniffer(args.interface)
    except KeyboardInterrupt:
        console.print("\n[bold red][!] Sniffing stopped by user.[/bold red]")

if __name__ == "__main__":
    main()

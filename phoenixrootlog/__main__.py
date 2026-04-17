import sys
import platform
import psutil
import socket
import getpass
import os
from datetime import datetime
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.table import Table

console = Console()

def banner():
    banner_text = Text("Welcome Mr. fury577", style="bold cyan")
    console.print(Panel(banner_text, title="[bold red]PhoenixRoot - Log[/bold red]", subtitle="Evidence Collector Tool", border_style="red"))

def collect_evidence():
    console.print("[bold yellow][!] Collecting system evidence...[/bold yellow]")
    
    # System Info
    table = Table(title="System Information", border_style="cyan")
    table.add_column("Property", style="bold")
    table.add_column("Value")
    
    table.add_row("OS", f"{platform.system()} {platform.release()} ({platform.version()})")
    table.add_row("Architecture", platform.machine())
    table.add_row("Hostname", socket.gethostname())
    table.add_row("Current User", getpass.getuser())
    table.add_row("Processors", f"{psutil.cpu_count(logical=True)} cores")
    table.add_row("Memory", f"{round(psutil.virtual_memory().total / (1024 ** 3), 2)} GB")
    
    console.print(table)
    
    # Network Info
    table_net = Table(title="Network Configuration", border_style="green")
    table_net.add_column("Interface", style="bold")
    table_net.add_column("IPv4 Address")
    table_net.add_column("Netmask")
    
    addrs = psutil.net_if_addrs()
    for interface, snics in addrs.items():
        for snic in snics:
            if snic.family == socket.AF_INET:
                table_net.add_row(interface, snic.address, snic.netmask)
    
    console.print(table_net)
    
    # Active Users
    table_users = Table(title="Active Users", border_style="blue")
    table_users.add_column("User", style="bold")
    table_users.add_column("Terminal")
    table_users.add_column("Host")
    table_users.add_column("Started")
    
    users = psutil.users()
    for user in users:
        table_users.add_row(user.name, user.terminal or "N/A", user.host or "local", datetime.fromtimestamp(user.started).strftime("%Y-%m-%d %H:%M:%S"))
    
    console.print(table_users)

    # Log to file
    log_file = f"evidence_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
    with open(log_file, "w") as f:
        f.write(f"PhoenixRoot Evidence Log - {datetime.now()}\n")
        f.write("="*50 + "\n")
        f.write(f"OS: {platform.system()} {platform.release()}\n")
        f.write(f"Hostname: {socket.gethostname()}\n")
        f.write(f"User: {getpass.getuser()}\n\n")
        f.write("Network Info:\n")
        for interface, snics in addrs.items():
            for snic in snics:
                if snic.family == socket.AF_INET:
                    f.write(f"  {interface}: {snic.address}\n")
    
    console.print(f"[bold green][+] Evidence saved to {log_file}[/bold green]")

def main():
    banner()
    try:
        collect_evidence()
    except Exception as e:
        console.print(f"[bold red][!] Error: {e}[/bold red]")

if __name__ == "__main__":
    main()

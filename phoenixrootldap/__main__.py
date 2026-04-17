import sys
import argparse
from ldap3 import Server, Connection, ALL, NTLM
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.table import Table

console = Console()

def banner():
    banner_text = Text("Welcome Mr. fury577", style="bold cyan")
    console.print(Panel(banner_text, title="[bold red]PhoenixRoot - LDAP[/bold red]", subtitle="LDAP Enumeration Tool", border_style="red"))

def enumerate_ldap(target, user, password, base_dn):
    console.print(f"[bold yellow][!] Connecting to {target}...[/bold yellow]")
    try:
        server = Server(target, get_info=ALL)
        if user and password:
            conn = Connection(server, user=user, password=password, authentication=NTLM, auto_bind=True)
        else:
            conn = Connection(server, auto_bind=True)
            console.print("[bold yellow][!] Connected anonymously.[/bold yellow]")

        console.print(f"[bold green][+] Connection successful![/bold green]")
        
        # General info
        console.print(Panel(f"Naming Contexts: {server.info.naming_contexts}", title="Server Info"))

        # Enumerating Users
        console.print("[bold yellow][!] Searching for users...[/bold yellow]")
        conn.search(base_dn, '(objectClass=user)', attributes=['sAMAccountName', 'description', 'mail'])
        
        table = Table(title="LDAP Users", border_style="cyan")
        table.add_column("Account Name", style="bold")
        table.add_column("Description")
        table.add_column("Email")
        
        for entry in conn.entries:
            table.add_row(
                str(entry.sAMAccountName),
                str(entry.description) if hasattr(entry, 'description') else "N/A",
                str(entry.mail) if hasattr(entry, 'mail') else "N/A"
            )
        
        console.print(table)
        
    except Exception as e:
        console.print(f"[bold red][!] LDAP Error: {e}[/bold red]")

def main():
    banner()
    parser = argparse.ArgumentParser(description="Basic LDAP Enumeration Tool")
    parser.add_argument("-t", "--target", required=True, help="Target IP or hostname")
    parser.add_argument("-u", "--user", help="Username for authentication (e.g. DOMAIN\\user)")
    parser.add_argument("-p", "--password", help="Password for authentication")
    parser.add_argument("-b", "--base", required=True, help="Base DN (e.g. DC=example,DC=com)")
    
    args = parser.parse_args()
    
    enumerate_ldap(args.target, args.user, args.password, args.base)

if __name__ == "__main__":
    main()

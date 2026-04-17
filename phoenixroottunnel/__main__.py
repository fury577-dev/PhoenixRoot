import sys
import argparse
import socket
import select
import threading
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

console = Console()

def banner():
    banner_text = Text("Welcome Mr. fury577", style="bold cyan")
    console.print(Panel(banner_text, title="[bold red]PhoenixRoot - Tunnel[/bold red]", subtitle="TCP Tunneling Tool", border_style="red"))

def handle_connection(client_socket, remote_host, remote_port):
    remote_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        remote_socket.connect((remote_host, remote_port))
    except Exception as e:
        console.print(f"[bold red][!] Could not connect to {remote_host}:{remote_port} - {e}[/bold red]")
        client_socket.close()
        return

    sockets = [client_socket, remote_socket]

    try:
        while True:
            read_sockets, _, _ = select.select(sockets, [], [])
            for sock in read_sockets:
                data = sock.recv(4096)
                if not data:
                    return
                if sock is client_socket:
                    remote_socket.sendall(data)
                else:
                    client_socket.sendall(data)
    except Exception:
        pass
    finally:
        client_socket.close()
        remote_socket.close()

def start_tunnel(local_port, remote_host, remote_port):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    try:
        server.bind(("0.0.0.0", local_port))
        server.listen(5)
        console.print(f"[bold yellow][!] Tunneling 0.0.0.0:{local_port} --> {remote_host}:{remote_port}[/bold yellow]")
        
        while True:
            client_socket, addr = server.accept()
            console.print(f"[bold green][+] New connection from {addr[0]}:{addr[1]}[/bold green]")
            thread = threading.Thread(target=handle_connection, args=(client_socket, remote_host, remote_port))
            thread.daemon = True
            thread.start()
    except Exception as e:
        console.print(f"[bold red][!] Error: {e}[/bold red]")
    finally:
        server.close()

def main():
    banner()
    parser = argparse.ArgumentParser(description="TCP Tunneling Tool")
    parser.add_argument("-l", "--local", type=int, help="Local port to listen on")
    parser.add_argument("-r", "--remote", help="Remote host to tunnel to")
    parser.add_argument("-p", "--port", type=int, help="Remote port to tunnel to")
    
    args = parser.parse_args()
    
    if not args.local or not args.remote or not args.port:
        parser.print_help()
        return

    try:
        start_tunnel(args.local, args.remote, args.port)
    except KeyboardInterrupt:
        console.print("\n[bold red][!] Tunneling stopped by user.[/bold red]")

if __name__ == "__main__":
    main()

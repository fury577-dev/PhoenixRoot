import sys
import argparse
import os
import http.server
import socketserver
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

console = Console()

def banner():
    banner_text = Text("Welcome Mr. fury577", style="bold cyan")
    console.print(Panel(banner_text, title="[bold red]PhoenixRoot - Host[/bold red]", subtitle="HTTP File Sharing Server", border_style="red"))

def start_server(port, directory):
    try:
        os.chdir(directory)
    except FileNotFoundError:
        console.print(f"[bold red][!] Error: Directory {directory} not found.[/bold red]")
        return
    except Exception as e:
        console.print(f"[bold red][!] Error: {e}[/bold red]")
        return

    handler = http.server.SimpleHTTPRequestHandler
    
    with socketserver.TCPServer(("", port), handler) as httpd:
        console.print(f"[bold yellow][!] Serving directory '{directory}' at port {port}...[/bold yellow]")
        console.print(f"[bold green][+] URL: http://localhost:{port}[/bold green]")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            console.print("\n[bold red][!] Server stopped by user.[/bold red]")
        except Exception as e:
            console.print(f"[bold red][!] Error: {e}[/bold red]")

def main():
    banner()
    parser = argparse.ArgumentParser(description="Simple HTTP File Sharing Server")
    parser.add_argument("-p", "--port", type=int, default=8000, help="Port to listen on (default: 8000)")
    parser.add_argument("-d", "--dir", default=".", help="Directory to share (default: current directory)")
    
    args = parser.parse_args()
    
    start_server(args.port, args.dir)

if __name__ == "__main__":
    main()

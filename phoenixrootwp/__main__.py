import sys
import os
import time
import argparse
import requests
import re
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from rich.console import Console
from rich.text import Text
from rich.table import Table
from rich.progress import Progress

console = Console()

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def banner():
    clear()
    message = "Welcome Mr. fury577"
    colors = ["red", "gold1"]
    styled_text = Text()
    for i, char in enumerate(message):
        color = colors[i % 2]
        styled_text.append(char, style=f"bold {color}")
        console.print(styled_text, end="\r", soft_wrap=True)
        time.sleep(0.02)
    console.print("\n")
    time.sleep(0.3)
    console.rule("[bold red]PhoenixRoot WordPress Reconnaissance Tool")

def get_wp_version(html, url):
    # Method 1: Meta Generator
    soup = BeautifulSoup(html, 'html.parser')
    generator = soup.find('meta', attrs={'name': 'generator'})
    if generator and 'WordPress' in generator.get('content', ''):
        return generator.get('content').replace('WordPress ', '')

    # Method 2: Readme.html
    try:
        r = requests.get(urljoin(url, 'readme.html'), timeout=5, verify=False)
        if r.status_code == 200:
            version_match = re.search(r'Version (\d+\.\d+\.?\d*)', r.text)
            if version_match:
                return version_match.group(1)
    except:
        pass

    return "Unknown"

def enumerate_users(url):
    users = []
    # Method 1: JSON API
    try:
        r = requests.get(urljoin(url, 'wp-json/wp/v2/users'), timeout=5, verify=False)
        if r.status_code == 200:
            data = r.json()
            for user in data:
                users.append(f"{user.get('slug')} (ID: {user.get('id')})")
    except:
        pass

    # Method 2: Author archives
    if not users:
        for i in range(1, 5):
            try:
                r = requests.get(urljoin(url, f'?author={i}'), timeout=5, verify=False, allow_redirects=True)
                if r.status_code == 200 and '/author/' in r.url:
                    username = r.url.strip('/').split('/')[-1]
                    users.append(username)
            except:
                pass
    return list(set(users))

def detect_plugins(html):
    plugins = set()
    matches = re.findall(r'/wp-content/plugins/([^/]+)/', html)
    for match in matches:
        plugins.add(match)
    return list(plugins)

def detect_theme(html):
    match = re.search(r'/wp-content/themes/([^/]+)/', html)
    if match:
        return match.group(1)
    return "Unknown"

def scan_wordpress(url):
    if not url.startswith('http'):
        url = 'http://' + url

    console.print(f"[bold yellow][*] Scanning Target:[/bold yellow] {url}\n")
    
    try:
        r = requests.get(url, timeout=10, verify=False)
        if r.status_code != 200:
            console.print(f"[bold red][!] Error: Target returned status code {r.status_code}[/bold red]")
            return
        
        html = r.text
        if 'wp-content' not in html and 'wp-includes' not in html:
            console.print("[bold red][!] Warning: Target does not appear to be running WordPress.[/bold red]")
            if input("[?] Continue anyway? (y/n): ").lower() != 'y':
                return

        with Progress() as progress:
            task = progress.add_task("[cyan]Reconnaissance in progress...", total=4)
            
            # 1. Version Detection
            version = get_wp_version(html, url)
            progress.update(task, advance=1, description="[cyan]Checking Version...")
            
            # 2. User Enumeration
            users = enumerate_users(url)
            progress.update(task, advance=1, description="[cyan]Enumerating Users...")
            
            # 3. Plugin Detection
            plugins = detect_plugins(html)
            progress.update(task, advance=1, description="[cyan]Detecting Plugins...")
            
            # 4. Theme Detection
            theme = detect_theme(html)
            progress.update(task, advance=1, description="[cyan]Identifying Theme...")

        # Results Table
        table = Table(title="[bold cyan]WordPress Intelligence Report[/bold cyan]", show_header=True, header_style="bold magenta")
        table.add_column("Category", style="dim")
        table.add_column("Result", style="yellow")

        table.add_row("WP Version", version)
        table.add_row("Theme", theme)
        table.add_row("Users Found", ", ".join(users) if users else "None Detected")
        table.add_row("Plugins Detected", f"{len(plugins)} identified")
        
        console.print(table)

        if plugins:
            console.print("\n[bold cyan][*] Identified Plugins:[/bold cyan]")
            for plugin in plugins:
                console.print(f" [-] {plugin}")

        # Check for sensitive files
        console.print("\n[bold cyan][*] Checking Sensitive Files:[/bold cyan]")
        sensitive_files = ['xmlrpc.php', 'wp-cron.php', 'wp-config.php.bak', '.htaccess', 'robots.txt']
        for s_file in sensitive_files:
            try:
                res = requests.get(urljoin(url, s_file), timeout=5, verify=False)
                status = f"[bold green]{res.status_code}[/bold green]" if res.status_code == 200 else f"[dim]{res.status_code}[/dim]"
                console.print(f" [-] {s_file.ljust(15)} : Status {status}")
            except:
                pass

    except Exception as e:
        console.print(f"[bold red][!] Critical Scan Error: {e}[/bold red]")

def main():
    parser = argparse.ArgumentParser(description="PhoenixRoot WordPress Recon - Gather info about WP sites")
    parser.add_argument("-u", "--url", help="Target WordPress URL")
    args = parser.parse_args()

    banner()
    
    if args.url:
        scan_wordpress(args.url)
    else:
        console.print("[bold yellow][?] Enter WordPress URL: [/bold yellow]", end="")
        url = input()
        if url:
            scan_wordpress(url)
        else:
            console.print("[bold red][!] No URL provided. Exiting.[/bold red]")

if __name__ == "__main__":
    import urllib3
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
    main()

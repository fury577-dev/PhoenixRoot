import sys
import os
import time
import argparse
import phonenumbers
from phonenumbers import geocoder, carrier, timezone
from rich.console import Console
from rich.text import Text
from rich.panel import Panel
from rich.table import Table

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
    console.rule("[bold red]PhoenixRoot Phone OSINT Toolkit")

def scan_phone(number):
    try:
        parsed_number = phonenumbers.parse(number)
        
        if not phonenumbers.is_valid_number(parsed_number):
            console.print("[bold red][!] Error: Invalid phone number format.[/bold red]")
            return

        # Basic Info
        location = geocoder.description_for_number(parsed_number, "en")
        service_provider = carrier.name_for_number(parsed_number, "en")
        time_zones = timezone.time_zones_for_number(parsed_number)
        
        # Formatted Output
        table = Table(title="[bold cyan]Phone Number Intelligence Results[/bold cyan]", show_header=True, header_style="bold magenta")
        table.add_column("Field", style="dim", width=20)
        table.add_column("Information", style="yellow")

        table.add_row("International Format", phonenumbers.format_number(parsed_number, phonenumbers.PhoneNumberFormat.INTERNATIONAL))
        table.add_row("National Format", phonenumbers.format_number(parsed_number, phonenumbers.PhoneNumberFormat.NATIONAL))
        table.add_row("E164 Format", phonenumbers.format_number(parsed_number, phonenumbers.PhoneNumberFormat.E164))
        table.add_row("Country Code", str(parsed_number.country_code))
        table.add_row("Location", location if location else "Unknown")
        table.add_row("Carrier", service_provider if service_provider else "Unknown")
        table.add_row("Time Zones", ", ".join(time_zones))
        table.add_row("Valid Number", str(phonenumbers.is_valid_number(parsed_number)))
        table.add_row("Possible Number", str(phonenumbers.is_possible_number(parsed_number)))

        console.print(table)
        
        # External links for further research
        console.print("\n[bold cyan][*] External Search Links:[/bold cyan]")
        console.print(f"[-] Google: https://www.google.com/search?q=%22{number}%22")
        console.print(f"[-] TrueCaller: https://www.truecaller.com/search/in/{number}")
        
    except Exception as e:
        console.print(f"[bold red][!] Error occurred: {e}[/bold red]")

def main():
    parser = argparse.ArgumentParser(description="PhoenixRoot Phone OSINT - Gather information about a phone number")
    parser.add_argument("-n", "--number", help="Phone number with country code (e.g., +91XXXXXXXXXX)")
    args = parser.parse_args()

    banner()
    
    if args.number:
        scan_phone(args.number)
    else:
        # Interactive mode
        console.print("[bold yellow][?] Enter phone number (with country code): [/bold yellow]", end="")
        number = input()
        if number:
            scan_phone(number)
        else:
            console.print("[bold red][!] No number provided. Exiting.[/bold red]")

if __name__ == "__main__":
    main()

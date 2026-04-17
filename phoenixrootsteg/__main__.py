import sys
import argparse
from PIL import Image
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.table import Table

console = Console()

def banner():
    banner_text = Text("Welcome Mr. fury577", style="bold cyan")
    console.print(Panel(banner_text, title="[bold red]PhoenixRoot - Steg[/bold red]", subtitle="LSB Steganography Tool", border_style="red"))

def msg_to_bin(msg):
    if isinstance(msg, str):
        return ''.join([format(ord(i), "08b") for i in msg])
    elif isinstance(msg, bytes) or isinstance(msg, bytearray):
        return ''.join([format(i, "08b") for i in msg])
    elif isinstance(msg, int):
        return format(msg, "08b")
    else:
        raise TypeError("Input type not supported")

def encode():
    parser = argparse.ArgumentParser(description="Hide text in an image.")
    parser.add_argument("image", help="Target image path")
    parser.add_argument("message", help="Message to hide")
    parser.add_argument("output", help="Output image path")
    args = parser.parse_args(sys.argv[2:])

    try:
        image = Image.open(args.image)
    except Exception as e:
        console.print(f"[bold red]Error opening image: {e}[/bold red]")
        return

    message = args.message + "###" # Terminator
    binary_message = msg_to_bin(message)
    data_len = len(binary_message)

    pixels = image.getdata()
    new_pixels = []
    bit_idx = 0

    for pixel in pixels:
        new_pixel = list(pixel)
        for i in range(3): # RGB
            if bit_idx < data_len:
                new_pixel[i] = new_pixel[i] & ~1 | int(binary_message[bit_idx])
                bit_idx += 1
        new_pixels.append(tuple(new_pixel))

    if bit_idx < data_len:
        console.print("[bold red]Message too long for this image![/bold red]")
        return

    new_image = Image.new(image.mode, image.size)
    new_image.putdata(new_pixels)
    new_image.save(args.output)
    console.print(f"[bold green]Success! Message hidden in {args.output}[/bold green]")

def decode():
    parser = argparse.ArgumentParser(description="Extract text from an image.")
    parser.add_argument("image", help="Target image path")
    args = parser.parse_args(sys.argv[2:])

    try:
        image = Image.open(args.image)
    except Exception as e:
        console.print(f"[bold red]Error opening image: {e}[/bold red]")
        return

    pixels = image.getdata()
    binary_data = ""
    for pixel in pixels:
        for val in pixel[:3]:
            binary_data += str(val & 1)

    all_bytes = [binary_data[i:i+8] for i in range(0, len(binary_data), 8)]
    decoded_message = ""
    for byte in all_bytes:
        decoded_message += chr(int(byte, 2))
        if decoded_message.endswith("###"):
            break

    final_message = decoded_message[:-3]
    console.print(f"[bold green]Decoded message:[/bold green] {final_message}")

def main():
    banner()
    if len(sys.argv) < 2:
        console.print("[bold red]Usage: python -m phoenixrootsteg [encode/decode] [options][/bold red]")
        return

    cmd = sys.argv[1]
    if cmd == "encode":
        encode()
    elif cmd == "decode":
        decode()
    else:
        console.print("[bold red]Unknown command. Use 'encode' or 'decode'.[/bold red]")

if __name__ == "__main__":
    main()

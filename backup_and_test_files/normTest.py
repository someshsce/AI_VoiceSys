from rich.console import Console

console = Console()

SYS = f"\n[bold red]SYSTEM[/bold red]"

while True:
    query = input("Enter a command: ")
    
    normalized_text = ' '.join(word.strip('.').lower() for word in query.strip().split())
    
    print([normalized_text])
    
    if any(cmd in normalized_text for cmd in ["stop", "keep quiet", "quiet", "stop speaking"]):
        console.print(f"{SYS} Stopping...")
        continue

    elif any(cmd in normalized_text for cmd in ["pause", "hold on"]):
        console.print(f"{SYS} Pausing...")
        continue

    elif any(cmd in normalized_text for cmd in ["resume", "continue"]):
        console.print(f"{SYS} Resuming...")
        continue
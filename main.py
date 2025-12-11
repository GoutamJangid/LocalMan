import typer
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
import brain
import subprocess

app = typer.Typer()
console = Console()

# --- ROBUST CLIPBOARD FUNCTION ---
def copy_to_clipboard(text):
    """
    Tries to copy to clipboard using native system tools.
    Supports Wayland (wl-copy) and X11 (xclip).
    Catches runtime errors so the app doesn't crash.
    """
    # Method 1: Try Wayland (Standard on Pop!_OS 22.04+)
    try:
        subprocess.run(['wl-copy', text], check=True, stderr=subprocess.DEVNULL)
        return True
    except Exception:
        pass # wl-copy failed, try next

    # Method 2: Try X11 (xclip) - Fallback
    try:
        process = subprocess.Popen(['xclip', '-selection', 'clipboard'], stdin=subprocess.PIPE)
        process.communicate(input=text.encode('utf-8'))
        return True
    except Exception:
        pass # xclip not found
    
    return False

@app.command()
def chat():
    """
    Starts the LocalMan interactive session.
    """
    console.print(Panel.fit("[bold cyan]LocalMan is Online[/bold cyan]\nType 'exit' to leave.", title="Welcome"))

    while True:
        # 1. Main Menu Prompt
        question = Prompt.ask("\n[bold green]You[/bold green]")
        
        # FIX 1: Handle empty inputs (just pressing Enter)
        if not question.strip():
            continue
        
        if question.strip().lower() in ["exit", "quit"]:
            console.print("[yellow]See ya![/yellow]")
            break

        # Show a spinner while the brain thinks
        with console.status("[bold green]Thinking...[/bold green]", spinner="dots"):
            data = brain.get_linux_command(question)

        # 2. Handle Invalid Requests
        if not data.get("valid", False):
            console.print(f"[bold red]❌ {data.get('explanation')}[/bold red]")
            continue

        # 3. Safety Warning
        if data.get("is_dangerous", False):
            console.print(Panel("[bold red]⚠️  WARNING: DESTRUCTIVE COMMAND DETECTED[/bold red]", border_style="red"))

        target_command = data['command']
        explanation = data['explanation']

        # 4. Display: Command First
        console.print(f"\n[bold white]Command:[/bold white] [on black]{target_command}[/on black]")
        console.print(f"[dim]{explanation}[/dim]")

        # Smart Flags Display
        raw_params = data.get("parameters", [])
        valid_params = [p for p in raw_params if p.get('flag') and p.get('meaning')]
        
        if valid_params:
            console.print("\n[dim]Key Flags:[/dim]")
            for p in valid_params:
                console.print(f"  [cyan]{p['flag']}[/cyan] : {p['meaning']}")

        console.print("\n[dim]-----------------------------------[/dim]") 
        console.print("[italic yellow]Drill Mode: Type the command above to learn it.[/italic yellow]")
        console.print("[dim](Type 'skip' to ask a new question)[/dim]")

        # 5. Drill Loop
        while True:
            user_input = Prompt.ask("[bold blue]Type Command >[/bold blue]")
            
            # FIX 2: Handle whitespace/case for Skip/Exit
            clean_input = user_input.strip().lower()

            if clean_input == 'skip':
                console.print("[yellow]Skipped.[/yellow]")
                break
            
            if clean_input in ['exit', 'quit']:
                console.print("[yellow]Exiting LocalMan. Bye![/yellow]")
                return 

            # FIX 3: Smart Validation (The "Dot" Fix)
            # We strip whitespace from both sides to compare cleanly
            is_perfect_match = (user_input.strip() == target_command.strip())
            
            # Check if user missed the trailing dot (e.g. "grep ." vs "grep")
            missed_dot = False
            if not is_perfect_match:
                if target_command.strip().endswith(" .") and user_input.strip() == target_command.strip()[:-2]:
                    is_perfect_match = True
                    missed_dot = True

            if is_perfect_match:
                console.print("[bold green]Correct! ✅[/bold green]")
                
                if missed_dot:
                    console.print("[dim italic](Tip: In real usage, don't forget the '.' to target the current folder)[/dim italic]")
                
                # Copy to Clipboard
                success = copy_to_clipboard(target_command)
                if success:
                    console.print("[dim]Command copied to clipboard! (Ctrl+V to paste)[/dim]")
                else:
                    console.print("[dim red](Copy failed. Install 'xclip' or 'wl-clipboard')[/dim red]")
                    
                break
            else:
                console.print(f"[red]Incorrect.[/red] Type: [bold white]{target_command}[/bold white]")

if __name__ == "__main__":
    app()

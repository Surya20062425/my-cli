import typer
from pathlib import Path
from rich.console import Console

app = typer.Typer(help="Surya folder creator")
console = Console()

@app.command()
def create():
    """Creates a folder named 'surya' in your current directory."""
    
    # Path.cwd() gets the Current Working Directory universally 
    target_path = Path.cwd() / "surya"
    
    try:
        # exist_ok=True prevents crashes if the folder already exists
        target_path.mkdir(exist_ok=True)
        
        # Check if folder is empty to give a smart message
        if not any(target_path.iterdir()):
            console.print("[bold green]✅ Success:[/bold green] Folder 'surya' created here.")
        else:
            console.print("[bold yellow]⚠️ Notice:[/bold yellow] Folder 'surya' already exists here.")
            
        console.print(f"[dim]Full path: {target_path}[/dim]")
        
    except PermissionError:
        console.print("[bold red]❌ Error:[/bold red] You don't have permission to create a folder here.")
    except Exception as e:
        console.print(f"[bold red]❌ Unexpected Error:[/bold red] {e}")

if __name__ == "__main__":
    app()
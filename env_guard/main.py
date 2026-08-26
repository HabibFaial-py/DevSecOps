import os
import sys
import io
import typer
from typing import Optional
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.markdown import Markdown
from dotenv import load_dotenv

load_dotenv()

class WarningFilter(io.TextIOWrapper):
    def write(self, s):
        if "automatic function calling" in s or "Models.generate_content" in s:
            return
        sys.__stderr__.write(s)

sys.stderr = WarningFilter(sys.stderr.buffer)

# Create main Typer instance
app = typer.Typer(help="Env Guard CLI tool")
console = Console()

def get_valid_api_key(api_key: str = None) -> str:
    """Retrieves API key from argument, environment, or interactive prompt."""
    key = api_key or os.getenv("GEMINI_API_KEY")
    
    if not key:
        console.print("[bold yellow]🔑 Gemini API Key required for AI audit.[/bold yellow]")
        # Set hide_input=False so terminal paste works cleanly without freezing
        key = typer.prompt("Please enter your Gemini API Key", hide_input=False)
    
    os.environ["GEMINI_API_KEY"] = key
    return key
    
@app.command(name="check")
def check(
    target_dir: str = typer.Argument(".", help="Directory to scan"),
    api_key: Optional[str] = typer.Option(None, "--api-key", "-k", help="Gemini API Key")
):
    """Scans the project directory for missing variables and exposed secrets."""
    typer.echo(f"Scanning directory: {target_dir}")
    console.print("\n[bold cyan]🔍 Running local code scans...[/bold cyan]")
    
    # Absolute package imports so both module and CLI mode work cleanly
    from env_guard.parsers.code_scanner import scan_project_for_env_vars
    from env_guard.parsers.secret_checker import scan_for_secrets
    
    referenced_vars = scan_project_for_env_vars(target_dir)
    secrets_found = scan_for_secrets(target_dir)
    missing_vars = [var for var in referenced_vars if var not in os.environ]

    table = Table(title="Env Guard Diagnostics", show_lines=True, header_style="bold magenta")
    table.add_column("Category", style="bold yellow")
    table.add_column("Details", style="white")

    table.add_row(
        "Variables Found in Code", 
        ", ".join(referenced_vars) if referenced_vars else "[dim]None detected[/dim]"
    )
    table.add_row(
        "Missing from Environment", 
        ", ".join(missing_vars) if missing_vars else "[green]All set ✓[/green]"
    )
    table.add_row(
        "Security Alerts", 
        f"[bold red]{len(secrets_found)} issues found[/bold red]" if secrets_found else "[green]0 issues ✓[/green]"
    )

    console.print(table)

    user_key = get_valid_api_key(api_key)

    with console.status("[bold magenta]🤖 Running CrewAI Auditor Analysis...[/bold magenta]", spinner="dots"):
        try:
            from env_guard.crew.audit_crew import run_agent_audit
            advice = run_agent_audit(missing_vars, secrets_found)
            
            formatted_advice = Markdown(str(advice))
            panel = Panel(
                formatted_advice,
                title="[bold green]🛡️ Agent Remediation Plan[/bold green]",
                subtitle="[dim]Powered by CrewAI & Gemini 2.5[/dim]",
                border_style="green",
                padding=(1, 2)
            )
            console.print("\n", panel)
            
        except Exception as e:
            if any(err in str(e) for err in ["401", "API_KEY_INVALID", "Unauthenticated"]):
                console.print("\n[bold red]❌ Error: Invalid Gemini API key provided.[/bold red]")
            else:
                console.print(f"\n[bold red]❌ Audit Failed:[/bold red] {e}")

if __name__ == "__main__":
    app()
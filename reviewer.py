import sys
from rich.console import Console
from analyzers.phpstan_runner import run_phpstan
from analyzers.psalm_runner import run_psalm
from ai.ai_suggester import get_ai_suggestions
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

console = Console()

def main(file_path):
    console.print(f"[bold cyan]Reviewing PHP file:[/bold cyan] {file_path}\n")

    # Step 1: Run static analyzers
    phpstan_issues = run_phpstan(file_path)
    psalm_issues = run_psalm(file_path)

    # Step 2: Send code to AI for suggestions
    ai_suggestions = get_ai_suggestions(file_path)

    # Step 3: Merge and print results
    console.print("[bold red]PHPStan Issues:[/bold red]")
    console.print(phpstan_issues or "No issues found")

    console.print("\n[bold magenta]Psalm Issues:[/bold magenta]")
    console.print(psalm_issues or "No issues found")

    console.print("\n[bold green]AI Suggestions:[/bold green]")
    console.print(ai_suggestions or "No suggestions found")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        console.print("[red]Usage: python reviewer.py <php_file_path>[/red]")
        sys.exit(1)
    main(sys.argv[1])
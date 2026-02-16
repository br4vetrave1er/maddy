import typer
import requests
import json
from rich.console import Console
from rich.table import Table
from rich.live import Live
from rich.markdown import Markdown

app = typer.Typer()
console = Console()

API_URL = "http://localhost:1055"

@app.command()
def chat(message: str, thread_id: str = "1", stream: bool = True):
    """
    Chat with Maddy. Use --stream to see real-time progress.
    """
    url = f"{API_URL}/stream" if stream else f"{API_URL}/chat"
    payload = {"message": message, "thread_id": thread_id}
    
    if stream:
        with requests.post(url, json=payload, stream=True) as response:
            try:
                response.raise_for_status()
                console.print(f"[bold green]Maddy (Thread {thread_id}):[/bold green]")
                for line in response.iter_lines():
                    if line:
                        decoded_line = line.decode('utf-8')
                        if decoded_line.startswith("data: "):
                            data_str = decoded_line.replace("data: ", "")
                            if data_str == "[DONE]":
                                break
                            try:
                                data = json.loads(data_str)
                                node = data.get("node")
                                content = data.get("content")
                                console.print(f"[bold blue][{node}][/bold blue] {content}")
                            except json.JSONDecodeError:
                                pass
            except Exception as e:
                console.print(f"[bold red]Error:[/bold red] {e}")
            if response.status_code == 200:
                data = response.json()
                console.print(f"[bold blue]Maddy:[/bold blue] {data.get('response')}")
            else:
                console.print(f"[bold red]Error {response.status_code}:[/bold red] {response.text}")

@app.command()
def repl(thread_id: str = "1"):
    """
    Start an interactive chat session with Maddy.
    """
    console.print(f"[bold green]Starting Maddy Session (Thread {thread_id}). Type 'exit' to quit.[/bold green]")
    while True:
        try:
            message = typer.prompt("You")
            if message.lower() in ["exit", "quit"]:
                break
            
            # Re-use the streaming logic for the repl
            url = f"{API_URL}/stream"
            payload = {"message": message, "thread_id": thread_id}
            
            with requests.post(url, json=payload, stream=True) as response:
                try:
                    response.raise_for_status()
                    for line in response.iter_lines():
                        if line:
                            decoded_line = line.decode('utf-8')
                            if decoded_line.startswith("data: "):
                                data_str = decoded_line.replace("data: ", "")
                                if data_str == "[DONE]":
                                    break
                                try:
                                    data = json.loads(data_str)
                                    node = data.get("node")
                                    content = data.get("content")
                                    # Color code agents
                                    color = "blue"
                                    if node == "Coder": color = "green"
                                    elif node == "Researcher": color = "cyan"
                                    elif node in ["Orchestrator", "Supervisor"]: color = "yellow"
                                    
                                    console.print(f"[bold {color}][{node}][/bold {color}] {content}")
                                except json.JSONDecodeError:
                                    pass
                except Exception as e:
                    console.print(f"[bold red]Error:[/bold red] {e}")

        except KeyboardInterrupt:
            console.print("\n[bold yellow]Session ended.[/bold yellow]")
            break

@app.command()
def list_tasks():
    """
    Lists active conversation threads (tasks).
    """
    try:
        response = requests.get(f"{API_URL}/threads")
        response.raise_for_status()
        threads = response.json().get("threads", [])
        
        table = Table(title="Active Tasks / Threads")
        table.add_column("Thread ID", style="cyan")
        table.add_column("Status", style="green")
        
        for t in threads:
            table.add_row(str(t), "Active") # Simple persistence status
            
        console.print(table)
    except Exception as e:
        console.print(f"[bold red]Error fetching tasks:[/bold red] {e}")

if __name__ == "__main__":
    app()

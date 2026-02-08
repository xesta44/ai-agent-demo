#!/usr/bin/env python3
"""
CLI interface for the AI Agent.
Run this to chat with the agent in your terminal.
"""

from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from agent import Agent

console = Console()


def main():
    console.print(Panel.fit(
        "[bold blue]🤖 AI Agent[/bold blue]\n"
        "Chat with an AI that knows your documents.\n"
        "Commands: [dim]/index[/dim] — reload docs | [dim]/clear[/dim] — reset memory | [dim]/quit[/dim] — exit",
        border_style="blue",
    ))

    agent = Agent()

    while True:
        try:
            user_input = console.input("\n[bold green]You:[/bold green] ").strip()

            if not user_input:
                continue

            if user_input == "/quit":
                console.print("[dim]Goodbye! 👋[/dim]")
                break

            if user_input == "/clear":
                agent.clear_memory()
                console.print("[dim]Memory cleared.[/dim]")
                continue

            if user_input == "/index":
                agent.ingest_documents()
                continue

            # Get response
            reply, sources = agent.respond(user_input)

            # Display response
            console.print(f"\n[bold blue]Agent:[/bold blue]")
            console.print(Markdown(reply))

            # Show sources if RAG was used
            if sources:
                source_names = ", ".join(set(s.split("/")[-1] for s in sources))
                console.print(f"[dim]📄 Sources: {source_names}[/dim]")

        except KeyboardInterrupt:
            console.print("\n[dim]Goodbye! 👋[/dim]")
            break


if __name__ == "__main__":
    main()

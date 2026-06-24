"""
TUI (Terminal User Interface) for Agent System.
Provides a terminal-based chat interface with provider selection.
"""

import os
import sys
from typing import Optional

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, Confirm
from rich.table import Table
from rich.text import Text
from rich.live import Live
from rich.layout import Layout
from rich.align import Align

from core.orchestrator import AgentOrchestrator
from core.llm_provider import llm_manager, ProviderFactory


class AgentSystemTUI:
    """Terminal User Interface for the Agent System."""
    
    def __init__(self):
        self.console = Console()
        self.orchestrator: Optional[AgentOrchestrator] = None
        self.running = True
    
    def display_header(self):
        """Display application header."""
        header = Text()
        header.append("🤖 ", style="bold")
        header.append("Software Building Agent System", style="bold blue")
        header.append(" - TUI Interface", style="dim")
        
        self.console.print(Panel(header, style="bold"))
    
    def display_status(self):
        """Display current system status."""
        table = Table(show_header=False, box=None, padding=(0, 1))
        table.add_column("Label", style="cyan")
        table.add_column("Value", style="white")
        
        if self.orchestrator:
            table.add_row("Phase:", self.orchestrator.current_phase)
            table.add_row("Agents:", "8 Active")
        
        table.add_row("LLM Provider:", llm_manager.get_current_model())
        
        self.console.print(table)
    
    def display_providers_menu(self):
        """Display available LLM providers."""
        self.console.print("\n[bold cyan]Available LLM Providers:[/bold cyan]")
        
        table = Table(show_header=True, header_style="bold magenta")
        table.add_column("#", style="dim")
        table.add_column("Provider", style="cyan")
        table.add_column("Description", style="white")
        
        providers = [
            ("1", "mock", "Mock Provider (No API Key Required)"),
            ("2", "xiaomi", "Xiaomi AI (Singapore Region)"),
            ("3", "openai", "OpenAI GPT-4"),
            ("4", "anthropic", "Anthropic Claude"),
        ]
        
        for num, name, desc in providers:
            table.add_row(num, name, desc)
        
        self.console.print(table)
    
    def configure_provider(self):
        """Configure LLM provider through TUI."""
        self.display_providers_menu()
        
        choice = Prompt.ask(
            "\nSelect provider",
            choices=["1", "2", "3", "4", "q"],
            default="1"
        )
        
        if choice == "q":
            return
        
        provider_map = {
            "1": "mock",
            "2": "xiaomi",
            "3": "openai",
            "4": "anthropic"
        }
        
        selected = provider_map[choice]
        
        if selected != "mock":
            api_key = Prompt.ask(
                f"Enter {selected.upper()} API Key",
                password=True
            )
            
            if selected == "xiaomi":
                region = Prompt.ask(
                    "Select region",
                    choices=["singapore", "china", "global"],
                    default="singapore"
                )
                llm_manager.configure_provider(selected, api_key, region=region)
            else:
                llm_manager.configure_provider(selected, api_key)
        
        try:
            llm_manager.set_provider(selected)
            self.console.print(f"\n[green]✓ Provider set to: {llm_manager.get_current_model()}[/green]")
        except Exception as e:
            self.console.print(f"\n[red]✗ Error: {e}[/red]")
    
    def initialize_orchestrator(self):
        """Initialize the orchestrator."""
        if not self.orchestrator:
            self.orchestrator = AgentOrchestrator()
            self.console.print("[green]✓ Agent System initialized[/green]")
    
    def display_welcome(self):
        """Display welcome message."""
        welcome_text = Text()
        welcome_text.append(
            "Hello! Welcome to the Software Building Agent System.\n\n"
            "I'm your personal assistant here to help you bring your software ideas to life.\n\n"
            "How can I help you today? Please tell me about your project idea!",
            style="white"
        )
        
        self.console.print(Panel(welcome_text, title="[bold blue]Chat Agent[/bold blue]", border_style="blue"))
    
    def display_message(self, role: str, content: str):
        """Display a chat message."""
        if role == "user":
            self.console.print(f"\n[yellow bold]You:[/yellow bold] {content}")
        else:
            self.console.print(Panel(content, title="[bold blue]Assistant[/bold blue]", border_style="blue"))
    
    def handle_chat(self):
        """Handle chat interaction."""
        self.initialize_orchestrator()
        
        while self.running:
            try:
                user_input = Prompt.ask(
                    "\n[yellow bold]Your message[/yellow bold]",
                    default=""
                ).strip()
                
                if not user_input:
                    continue
                
                # Check for commands
                if user_input.lower() in ["quit", "exit", "/quit", "/exit"]:
                    self.running = False
                    break
                
                if user_input.lower() in ["help", "/help"]:
                    self.display_help()
                    continue
                
                if user_input.lower() in ["provider", "/provider", "providers"]:
                    self.configure_provider()
                    continue
                
                if user_input.lower() in ["status", "/status"]:
                    self.display_status()
                    continue
                
                # Process as chat message
                response = self.orchestrator.receive_user_message(user_input)
                self.display_message("assistant", response)
                
            except KeyboardInterrupt:
                self.console.print("\n[yellow]Use 'quit' or Ctrl+D to exit[/yellow]")
            except EOFError:
                self.running = False
                break
    
    def display_help(self):
        """Display help information."""
        help_table = Table(show_header=True, header_style="bold cyan")
        help_table.add_column("Command", style="yellow")
        help_table.add_column("Description", style="white")
        
        commands = [
            ("/help", "Show this help message"),
            ("/provider", "Configure LLM provider"),
            ("/status", "Show current status"),
            ("/quit", "Exit the application"),
            ("quit", "Exit the application"),
        ]
        
        for cmd, desc in commands:
            help_table.add_row(cmd, desc)
        
        self.console.print("\n[bold cyan]Available Commands:[/bold cyan]")
        self.console.print(help_table)
    
    def run(self):
        """Run the TUI application."""
        self.console.clear()
        self.display_header()
        self.display_status()
        self.display_welcome()
        self.handle_chat()
        
        self.console.print("\n[bold green]Thank you for using the Agent System![/bold green]")


def main():
    """Main entry point for TUI."""
    console = Console()
    
    console.print("[bold blue]Starting Agent System TUI...[/bold blue]\n")
    
    # Show initial provider info
    console.print(f"Current LLM Provider: [cyan]{llm_manager.get_current_model()}[/cyan]")
    console.print(f"Available providers: [white]{', '.join(ProviderFactory.list_providers())}[/white]\n")
    
    tui = AgentSystemTUI()
    tui.run()


if __name__ == "__main__":
    main()

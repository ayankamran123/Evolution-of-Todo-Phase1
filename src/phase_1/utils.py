import random
import datetime
from pyfiglet import figlet_format
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

console = Console()

TIPS = [
    "Type 'view' to see all your items.",
    "Use 'search <keyword>' to quickly find an item.",
    "The 'filter' command is powerful! Try 'filter category Tech'.",
    "Organize your view with 'sort price desc'.",
    "Use the 'new' command for a step-by-step wizard to add items.",
    "Made a mistake? The 'undo' command can revert deletes and updates.",
]

class AuditLog:
    def __init__(self, log_file="audit.log"):
        self.log_file = log_file

    def log_action(self, action: str, details: str):
        """Logs an action with its details and timestamp to the audit file."""
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"{timestamp} | {action.upper()} | {details}\n"
        with open(self.log_file, "a") as f:
            f.write(log_entry)

    def get_recent_actions(self, limit=10) -> list[str]:
        """Retrieves the last 'limit' log entries from the audit file."""
        try:
            with open(self.log_file, "r") as f:
                lines = f.readlines()[-limit:]
            return lines
        except FileNotFoundError:
            return []

def display_tip_of_the_day():
    """Selects and displays a random tip in a panel."""
    tip = random.choice(TIPS)
    console.print(
        Panel(
            Text(tip, style="italic yellow"),
            title="[bold cyan]💡 Tip of the Day[/bold cyan]",
            border_style="cyan",
            expand=False,
        ),
        justify="center",
    )


def display_startup_banner():
    """Displays the startup banner."""
    ascii_art = figlet_format("Console app", font="slant")
    console.print(Text(ascii_art, style="bold magenta"), justify="center")
    welcome_message = Text(
        "Welcome to Console app! Your personal task management CLI.", style="bold green"
    )
    quote = Text(
        '"The secret of getting ahead is getting started." - Mark Twain',
        style="italic cyan",
    )

    welcome_panel = Panel(
        Text.assemble(welcome_message, "\n", quote),
        title="Welcome",
        border_style="green",
        expand=False,
    )
    console.print(welcome_panel, justify="center")


def display_items_table(items: dict[int, "Item"]):
    """Displays items in a rich table."""
    if not items:
        console.print(
            Panel(
                "[bold yellow]No items available.[/bold yellow]",
                title="Empty",
                border_style="yellow",
            )
        )
        return

    table = Table(
        title="Todo List",
        border_style="blue",
        show_header=True,
        header_style="bold magenta",
    )
    table.add_column("ID", style="cyan", no_wrap=True)
    table.add_column("Name", style="bold white")
    table.add_column("Description")
    table.add_column("Price", style="green")
    table.add_column("Qty", style="yellow")
    table.add_column("Category", style="blue")
    table.add_column("Status")

    for item_id in sorted(items.keys()):
        item = items[item_id]
        status = "✅" if item.completed else "⏳"
        table.add_row(
            str(item.id),
            item.name,
            item.description,
            f"{item.price:.2f}",
            str(item.quantity),
            item.category,
            status,
        )
    console.print(table)


def display_help_menu():
    """Displays a professional help menu."""
    core_commands = Text.assemble(
        ("add", "bold cyan"),
        " <name> <desc> <price> <qty> <category> - Add a new item\n",
        ("delete", "bold cyan"),
        " <id> - Delete an item\n",
        ("update", "bold cyan"),
        " <id> <field> <value> - Update an item",
    )

    discovery_commands = Text.assemble(
        ("view", "bold cyan"),
        " - View all items\n",
        ("search", "bold cyan"),
        " <keyword> - Search for items\n",
        ("filter", "bold cyan"),
        " <field> <value> - Filter items",
    )

    extra_commands = Text.assemble(
        ("complete", "bold cyan"),
        " <id> - Mark an item as complete\n",
        ("sort", "bold cyan"),
        " <field> [desc] - Sort items\n",
        ("category_totals", "bold cyan"),
        " - View category totals",
    )

    help_panel = Panel(
        Text.assemble(
            ("📝 Core Commands", "bold green"),
            "\n",
            core_commands,
            "\n",
            ("🔍 Discovery Commands", "bold yellow"),
            "\n",
            discovery_commands,
            "\n",
            ("✨ Extra Commands", "bold magenta"),
            "\n",
            extra_commands,
        ),
        title="Help Menu",
        border_style="blue",
        expand=False,
    )
    console.print(help_panel)


def display_success_message(message: str):
    """Displays a success message in a green panel."""
    console.print(
        Panel(Text.assemble("✅ ", message), style="bold green", border_style="green")
    )


def display_error_message(message: str):
    """Displays an error message in a red panel."""
    console.print(
        Panel(Text.assemble("⚠️ ", message), style="bold red", border_style="red")
    )

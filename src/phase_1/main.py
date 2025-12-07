import shlex
from time import sleep

from rich.prompt import Prompt

from src.phase_1.services import item_service
from src.phase_1.utils import (
    console,
    display_error_message,
    display_help_menu,
    display_items_table,
    display_startup_banner,
    display_success_message,
    display_tip_of_the_day,
)


def interactive_add_item():
    """Guides the user through adding an item step-by-step."""
    console.print("\n[bold green]-- New Item Wizard --[/bold green]")
    name = Prompt.ask("Enter item name")
    description = Prompt.ask("Enter description", default="")

    price = None
    while price is None:
        try:
            price_str = Prompt.ask("Enter price")
            price = float(price_str)
        except ValueError:
            display_error_message("Invalid price. Please enter a number (e.g., 10.99).")

    quantity = None
    while quantity is None:
        try:
            qty_str = Prompt.ask("Enter quantity", default="1")
            quantity = int(qty_str)
        except ValueError:
            display_error_message("Invalid quantity. Please enter a whole number.")

    category = Prompt.ask(
        "Choose a category",
        choices=["Work", "Personal", "Food", "Tech"],
        default="Personal",
    )

    item = item_service.add_item(name, description, price, quantity, category)
    display_success_message(f"Item '{item.name}' (ID: {item.id}) added successfully.")


def parse_and_execute_command(command_line: str):
    try:
        parts = shlex.split(command_line)
        if not parts:
            return

        command = parts[0].lower()

        if command in ("add", "new"):
            if len(parts) > 1:  # Legacy add command
                name = parts[1]
                description = parts[2] if len(parts) > 2 else ""
                price = float(parts[3]) if len(parts) > 3 else 0.0
                quantity = int(parts[4]) if len(parts) > 4 else 1
                category = parts[5] if len(parts) > 5 else ""
                item = item_service.add_item(
                    name, description, price, quantity, category
                )
                display_success_message(
                    f"Item '{item.name}' (ID: {item.id}) added successfully."
                )
            else:  # Wizard mode
                interactive_add_item()

        elif command == "delete":
            item_id = int(parts[1])
            if item_service.delete_item(item_id):
                display_success_message(f"Item with ID {item_id} deleted successfully.")
            else:
                display_error_message(f"Error: Item with ID {item_id} not found.")

        elif command == "update":
            item_id = int(parts[1])
            update_args = {}
            i = 2
            while i < len(parts):
                field = parts[i].lower()
                value = parts[i + 1]
                if field == "price":
                    update_args[field] = float(value)
                elif field == "quantity":
                    update_args[field] = int(value)
                elif field == "status":
                    update_args[field] = value.lower() == "true"
                else:
                    update_args[field] = value
                i += 2

            item = item_service.update_item(item_id, **update_args)
            if item:
                display_success_message(f"Item with ID {item_id} updated successfully.")
            else:
                display_error_message(f"Error: Item with ID {item_id} not found.")

        elif command == "view":
            console.clear()
            items = item_service.view_items()
            display_items_table(items)

        elif command == "complete":
            item_id = int(parts[1])
            item = item_service.mark_complete(item_id)
            if item:
                status_text = "Completed" if item.completed else "Pending"
                display_success_message(
                    f"Item with ID {item_id} marked as {status_text}."
                )
            else:
                display_error_message(f"Error: Item with ID {item_id} not found.")

        elif command == "filter":
            filter_args = {}
            i = 1
            while i < len(parts):
                param = parts[i].lower()
                value = parts[i + 1]
                if param == "status":
                    filter_args[param] = value.lower()
                elif param == "category":
                    filter_args[param] = value
                elif param == "min_price":
                    filter_args[param] = float(value)
                elif param == "max_price":
                    filter_args[param] = float(value)
                i += 2

            filtered_items = item_service.filter_items(**filter_args)
            if filtered_items:
                console.clear()
                display_items_table(filtered_items)
            else:
                display_error_message("No items match the specified criteria.")

        elif command == "search":
            keyword = parts[1]
            with console.status("Processing...", spinner="dots", spinner_style="green"):
                sleep(0.5)
                matching_items = item_service.search_items(keyword)
            if matching_items:
                console.clear()
                display_items_table(matching_items)
            else:
                display_error_message(f"No items found matching '{keyword}'.")

        elif command == "help":
            display_help_menu()

        elif command == "sort":
            sort_by = parts[1].lower() if len(parts) > 1 else "id"
            reverse = parts[2].lower() == "desc" if len(parts) > 2 else False
            items = item_service.get_all_items()
            sorted_items = item_service.sort_items(items, sort_by, reverse)
            console.clear()
            display_items_table(sorted_items)

        elif command == "clear_completed":
            count = item_service.clear_completed_items()
            display_success_message(f"{count} completed items cleared.")

        elif command == "category_totals":
            totals = item_service.get_category_totals()

            if totals:
                console.print("\nCategory Totals:")
                for category, total in totals.items():
                    console.print(f"  {category}: {total:.2f}")
            else:
                display_error_message("No categories with items found.")

        elif command == "save":
            with console.status(
                "Saving items...", spinner="dots", spinner_style="green"
            ):
                sleep(0.30)
                item_service.save_items()
            display_success_message("Items saved successfully.")

        elif command == "load":
            with console.status(
                "Loading items...", spinner="dots", spinner_style="green"
            ):
                sleep(0.5)
                item_service.load_items()
            display_success_message("Items loaded successfully.")

        elif command == "export":
            with console.status(
                "Exporting data...", spinner="dots", spinner_style="green"
            ):
                sleep(0.5)
                if item_service.export_items_to_csv():
                    display_success_message(
                        "Data exported to todo_report.csv successfully!"
                    )
                else:
                    display_error_message("No items to export.")

        elif command == "undo":
            if item_service.undo():
                display_success_message("Last action undone successfully.")
            else:
                display_error_message("Nothing to undo.")

        else:
            display_error_message(
                f"Error: Unknown command '{command}'. Type 'help' for available commands."
            )

    except (ValueError, IndexError) as e:
        display_error_message(f"Error: Invalid command or arguments. {e}")
    except Exception as e:
        display_error_message(f"An unexpected error occurred: {e}")


def run_console_app():
    display_startup_banner()
    display_tip_of_the_day()
    while True:
        try:
            command_line = console.input("[bold cyan]Command > [/]").strip()
            if command_line.lower() == "exit":
                console.print("Exiting Item Tracker. Goodbye!")
                break
            parse_and_execute_command(command_line)
        except KeyboardInterrupt:
            console.print("\nExiting Item Tracker. Goodbye!")
            break


if __name__ == "__main__":
    run_console_app()
